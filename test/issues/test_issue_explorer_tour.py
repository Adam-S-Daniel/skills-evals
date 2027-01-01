#!/usr/bin/env python3
"""scripts/explorer_tour.py: the front page's words and stories, counted from
the same runs as the item pages (Adam, 2026-12-31).

The results trees are small and invented. Two tests read the committed
explorer/tour.yml against the committed fixtures. Nothing reads the network or
the clock.
"""

from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT / part) for part in ("scripts", "harness", "test", "test/issues")]

import compute_gates  # noqa: E402
import explorer_tour  # noqa: E402
from test_issue_72_explorer_data import MANIFEST, Tree  # noqa: E402

PROMPT = "Do the\n  thing,\nplease.\n"


def story(**extra) -> dict:
    return {"id": "one", "tab": "A mistake", "kind": "skill", "subject": "alpha", "outcome": "kept",
            "mistake": {"date": "2026-10-01", "text": "It went wrong.", "quote": None, "url": "https://github.com/a/b"},
            "fix": {"quote": "Do it right.", "url": "https://github.com/a/b"},
            "eval": {"fixture": "fx-one", "checks": {"c0": "First thing", "c1": "Second thing"}, "replies": None},
            "verdict": "It stays.", **extra}


def fixture_file(evals: Path, directory: str, checks: int = 2) -> None:
    path = evals / directory / "fixture.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump({"prompt": PROMPT,
                                    "objective_checks": [{"id": f"c{i}", "type": "file_exists"}
                                                         for i in range(checks)]}), encoding="utf-8")


class Case(unittest.TestCase):
    def setUp(self) -> None:
        self.t = Tree(self)
        fixture_file(self.t.evals, "alpha/fx-one")
        # Two runs: c0 passes with in both and without in none, c1 passes everywhere but one trial.
        self.t.pair("alpha", "20261029T100000Z", [Tree.trial(2, 2, None, 0.1)], [Tree.trial(0, 2, None, 0.1)],
                    fixture="fx-one")
        self.t.pair("alpha", "20261030T100000Z", [Tree.trial(1, 2, None, 0.2)], [Tree.trial(0, 2, None, 0.2)],
                    fixture="fx-one")
        self.tour = self.t.root / "explorer" / "tour.yml"

    def write(self, *stories: dict) -> None:
        self.tour.parent.mkdir(exist_ok=True)
        self.tour.write_text(yaml.safe_dump({"words": {"head": "Head"}, "stories": list(stories)}), encoding="utf-8")

    def doc(self, **changes) -> dict:
        return {"skills": [{"name": "alpha"}], "removed_skills": [], "hooks": None,
                "guidance": {"sections": [{"id": "sec-one"}], "removed": []}, **changes}

    def build(self, doc: dict | None = None, as_of: str = "20261031T210000Z") -> dict | None:
        index = compute_gates.build_index(self.t.tree, self.t.evals, as_of)
        return explorer_tour.build(doc or self.doc(), index, self.t.evals, as_of)


class CountTests(Case):
    def test_the_counts_come_from_the_paired_runs(self):
        self.write(story())
        (told,) = self.build()["stories"]
        self.assertEqual(told["eval"], {
            "fixture": "fx-one", "prompt": "Do the thing, please.", "attempts": 2, "attempts_without": 2,
            "checks": [{"id": "c0", "label": "First thing", "with": 2, "without": 0},
                       {"id": "c1", "label": "Second thing", "with": 1, "without": 0}],
            "tasks": 1, "all": {"with": 3, "without": 0, "total": 4, "total_without": 4}, "replies": None})
        self.assertEqual(told["mistake"]["date"], "2026-10-01")
        self.assertEqual((told["before"], told["after"], told["removal_url"]), (None, None, None))

    def test_the_document_carries_the_block_and_it_matches_the_contract(self):
        self.write(story())
        doc = self.t.build(MANIFEST)
        self.assertEqual(doc["tour"]["stories"][0]["eval"]["all"]["with"], 3)
        mine = next(s for s in doc["skills"] if s["name"] == "alpha")
        self.assertEqual(sum(r["with"]["checks_passed"] for r in mine["runs"]), 3, "the item page's own total")
        schema = json.loads((ROOT / "explorer" / "schema.json").read_text(encoding="utf-8"))
        jsonschema.validate(doc["tour"], {**schema["properties"]["tour"], "$defs": schema["$defs"]},
                            cls=jsonschema.Draft202012Validator)

    def test_a_run_older_than_the_window_counts_only_for_a_removed_subject(self):
        later = "20270601T000000Z"
        self.write(story())
        self.assertEqual(self.build(as_of=later)["stories"][0]["eval"]["attempts"], 0)
        self.write(story(outcome="removed", verdict="Removed on {date}."))
        gone = self.doc(skills=[], removed_skills=[{"name": "alpha", "date": "2027-03-05"}])
        (told,) = self.build(gone, as_of=later)["stories"]
        self.assertEqual((told["eval"]["attempts"], told["verdict"]), (2, "Removed on March 5, 2027."))

    def test_a_hard_checks_story_carries_the_notes_numbers(self):
        for arm, mode, passed in (("with_guidance_full", "full", 3),
                                  ("without_guidance_full_minus_section", "full-minus-section", 1)):
            self.t.guidance_arm("sec-one", "20261030T100000Z", arm, mode, passed)
        told = story(kind="check", subject="a-check", after="Refused {blocked}.",
                     before={"section": "sec-one", "text": "Little: {with}."})
        del told["eval"]
        self.write(told)
        (out,) = self.build(self.doc(hooks={"checks": [{"name": "a-check"}]}))["stories"]
        self.assertEqual(out["before"], {"section": "sec-one", "text": "Little: {with}.", "with": 3, "without": 1,
                                         "total": 4, "total_without": 4})
        self.assertIsNone(out["eval"])
        with self.assertRaisesRegex(explorer_tour.TourError, "story one.*a-check"):
            self.build(self.doc(hooks={"checks": []}))

    def test_filled_replies_are_accepted(self):
        reply = {"date": "2026-10-30", "model": "model-a", "with": {"text": "Yes.", "passed": ["c0"]},
                 "without": {"text": "No.", "passed": []}}
        told = story()
        told["eval"]["replies"] = reply
        self.write(told)
        self.assertEqual(self.build()["stories"][0]["eval"]["replies"], reply)
        told["eval"]["replies"] = {**reply, "without": {"text": "No.", "passed": ["c9"]}}
        self.write(told)
        with self.assertRaisesRegex(explorer_tour.TourError, "story one.*passed"):
            self.build()


class RefusalTests(Case):
    def test_no_file_gives_no_key(self):
        self.assertIsNone(self.build())
        self.assertNotIn("tour", self.t.build(MANIFEST))

    def test_a_missing_thing_is_named_with_its_story(self):
        unlabeled = story()
        del unlabeled["eval"]["checks"]["c1"]
        lost = story()
        lost["eval"]["fixture"] = "fx-two"
        for told, missing in ((unlabeled, "no label for check: c1"), (lost, "no fixture fx-two"),
                              (story(subject="delta"), "delta is not in the document"),
                              (story(outcome="removed"), "no removed skill alpha")):
            with self.subTest(missing):
                self.write(told)
                with self.assertRaisesRegex(explorer_tour.TourError, f"story one: .*{missing}"):
                    self.build()

    def test_a_kept_story_of_a_removed_subject_is_refused(self):
        self.write(story())
        with self.assertRaisesRegex(explorer_tour.TourError, "removed, but the story says kept"):
            self.build(self.doc(skills=[{"name": "alpha", "removal": {"state": "removed", "since": "2026-10-30"}}]))


class CommittedTourTests(unittest.TestCase):
    PATH = ROOT / "explorer" / "tour.yml"

    def test_every_check_of_each_chosen_fixture_has_a_label(self):
        tour = explorer_tour.load(explorer_tour.tour_path(ROOT / "evals"))
        evals = [s for s in tour["stories"] if s["kind"] != "check"]
        self.assertTrue(evals)
        for told in evals:
            with self.subTest(told["id"]):
                _prompt, ids = explorer_tour.fixture(ROOT / "evals", told["kind"], told["subject"],
                                                     told["eval"]["fixture"], told["id"])
                labels = told["eval"]["checks"]
                self.assertEqual(sorted(labels), sorted(ids))
                for label in labels.values():
                    self.assertLessEqual(len(label.split()), 9, label)

    def test_the_words_are_plain(self):
        text = self.PATH.read_text(encoding="utf-8")
        self.assertIsNone(re.search("[\u2013\u2014]", text))
        tour = yaml.safe_load(text)
        said = json.dumps(tour, default=str)
        self.assertIsNone(re.search(r"\b(?:test|tests|cut|retire|retired)\b", said, re.I))

    def test_the_window_is_the_pages_own(self):
        rules = (ROOT / "explorer" / "src" / "core" / "rules.js").read_text(encoding="utf-8")
        self.assertIn(f"WINDOW_WEEKS = {explorer_tour.WINDOW_WEEKS};", rules)


if __name__ == "__main__":
    unittest.main()
