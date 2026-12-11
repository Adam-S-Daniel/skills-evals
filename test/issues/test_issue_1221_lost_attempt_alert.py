"""A lost improve attempt is alerted, not only classified (skills-evals#1221).

PR 1225 made an accepted attempt with no pushed branch `lost` instead of
`rejected`. That fix said nothing to anyone: the remaining part of the issue
is one `half-built-or-broken` issue per lost fire run, filed by the weekly
sweep's work-issues job (scripts/work_item_issues.py) from a `lost-attempt`
work item (scripts/plan_week.py, `lost_attempt_items`).
"""
import io
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import plan_week  # noqa: E402
import work_item_issues  # noqa: E402
from test_issue_fire_deadlines import FakeGh  # noqa: E402

NOW = datetime(2026, 12, 10, 12, 0, tzinfo=timezone.utc)
LOST = {"mode": "guidance-improve", "subject": "turn-lessons-into-checks",
        "fire_run": 45387027953, "at": "2026-12-08T11:45:14Z"}
ITEM = {"kind": "lost-attempt", "change_type": None, "route": "issue", **LOST}


def record(key, subject, outcome, fire_run, at):
    return {key: subject, "fire_run": fire_run, "at": at, "outcome": outcome, "run_id": None}


class LostAttemptItemTests(unittest.TestCase):
    def test_only_a_recent_lost_attempt_is_listed(self):
        recent = (NOW - timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        old = (NOW - timedelta(days=30)).strftime("%Y-%m-%dT%H:%M:%SZ")
        records = [record("skill", "a-skill", "lost", 1, recent),
                   record("skill", "b-skill", "rejected", 2, recent),
                   record("skill", "c-skill", "lost", 3, old)]
        grecords = [record("section", "some-section", "lost", 4, recent)]
        items = plan_week.lost_attempt_items(records, grecords, NOW)
        self.assertEqual(
            [(i["mode"], i["subject"], i["fire_run"]) for i in items],
            [("improve", "a-skill", 1), ("guidance-improve", "some-section", 4)])

    def test_a_private_skill_is_never_listed(self):
        recent = (NOW - timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        records = [record("skill", "secret-skill", "lost", 1, recent)]
        self.assertEqual(
            plan_week.lost_attempt_items(records, [], NOW, frozenset({"secret-skill"})), [])

    def test_the_plan_carries_a_lost_attempt_to_its_work_items(self):
        # gather puts the items in ctx["lost_attempts"]; eval_items must pass
        # them on, or the work-issues job never sees one.
        ctx = {"model_weights": {}, "removal_prs": [], "cells": [], "reservation": 0.035,
               "overrun": 0.005, "points_per_usd": None, "lost_attempts": [LOST]}
        _, work = plan_week.eval_items(ctx, NOW)
        self.assertEqual([w for w in work if w["kind"] == "lost-attempt"], [ITEM])


class LostAttemptIssueTests(unittest.TestCase):
    def run_main(self, work, issues):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "items.json"
            path.write_text(json.dumps({"routine_down": False, "work": work}), encoding="utf-8")
            gh = FakeGh(issues)
            code = work_item_issues.main(["--items", str(path)], gh=gh, out=io.StringIO())
        return code, gh.calls

    def creates(self, calls):
        return [(args, stdin) for args, stdin in calls if args[:2] == ["issue", "create"]]

    def test_one_issue_per_fire_run_labeled_half_built_or_broken(self):
        code, calls = self.run_main([ITEM], [])
        self.assertEqual(code, 0)
        (args, body), = self.creates(calls)
        self.assertIn("<!-- skills-evals:lost-attempt:45387027953 -->", body)
        self.assertIn("actions/runs/45387027953", body)
        labels = [args[i + 1] for i, a in enumerate(args) if a == "--label"]
        self.assertEqual(labels, ["half-built-or-broken"])
        self.assertIn("half-built-or-broken", work_item_issues.LABELS)

    def test_an_open_issue_is_not_filed_twice(self):
        body = "<!-- skills-evals:lost-attempt:45387027953 -->\n"
        code, calls = self.run_main([ITEM], [{"number": 5, "state": "open", "body": body}])
        self.assertEqual((code, self.creates(calls)), (0, []))

    def test_the_issue_closes_once_the_attempt_leaves_the_report_window(self):
        body = "<!-- skills-evals:lost-attempt:45387027953 -->\n"
        code, calls = self.run_main([], [{"number": 5, "state": "open", "body": body}])
        self.assertEqual(code, 0)
        self.assertEqual([args[:2] for args, _ in calls if args[0] == "issue"],
                         [["issue", "comment"], ["issue", "close"]])

    def test_a_malformed_item_writes_nothing(self):
        for bad in ({**ITEM, "fire_run": "x"}, {**ITEM, "mode": "other"},
                    {**ITEM, "subject": "../x"}, {**ITEM, "at": "soon"}):
            with self.subTest(bad=bad):
                code, calls = self.run_main([bad], [])
                self.assertEqual((code, self.creates(calls)), (2, []))


if __name__ == "__main__":
    unittest.main()
