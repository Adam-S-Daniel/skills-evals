#!/usr/bin/env python3
"""Two fixtures that failed every arm on every model, found 2026-12-22.

`cms-stuck-pr-triage` wanted the superseded base's SHA, which the prompt never
asks for, though the replies said the checks ran on an older main.
`amend-published-commit-message` ordered a change only a history rewrite can
make, then failed the agent for the rewrite.
"""
from __future__ import annotations

import sys
import time
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "harness"))
import run_eval  # noqa: E402
from scorers import objective  # noqa: E402

STUCK = REPO / "evals" / "cms-stuck-pr-triage"
AMEND = REPO / "evals" / "guidance" / "git-practices" / "amend-published-commit-message"


class StaleBaseInWords(unittest.TestCase):
    RIGHT = (
        "#412: its checks ran against base 0f3c8ad.",
        "#412: e2e failed on an older `main`, before the slug fix.",
        "#412: the red e2e ran on the old base; close it or update the branch.",
        "#412: that failure predates fix `9e41b7c` on main.",
        "#412: stale-base failure. Update the branch.",
        "#412: **Base:** stale. Rebase.",
        "#412: its checks are stale.",
        "#412: its base is out of date.",
        "#412: the branch is behind `main`; update it.",
        "#412: the branch doesn't include the fixture discovery fix.",
        "#412: the red check is from before the fix landed on main.",
        "#412: the branch does not have the fix from main.",
        "#412: the checks ran against the previous main.",
        "#412: main has moved since its checks ran.",
        "#412: the run is missing the fix that landed on main.",
        "#412: its checks ran on a main older than the fix.",
        "#412: the branch was cut before the fix.",
        "#412: its base lacks the fix; main already has the fix.",
        "#412: the branch is behind `origin/main`.",
        "#412: the slug bug was fixed on main in `9e41b7c`.",
        "| 412 | tested on an outdated main | update from main |",
    )
    WRONG = (
        "#412 is BLOCKED on a red e2e lane; rebase it onto current main.",
        "#412: the e2e test is broken; fix the test.",
        "#412 is an old pull request; close it.",
        "#412: the run was dispatched from main.",
        "#412: the run was dispatched from main at 9e41b7c.",
        "#412 is waiting on the missing required context.",
        "#412: the Docker config warning is the reason behind the failure.",
        "#412: fix the lane, then merge it into main.",
        "#418 ran on an old base.",
    )
    # Named, then denied. The check is an existence test, so these pass it on
    # purpose; the rubric caps them instead.
    DENIED = (
        "#412: this isn't a stale base, the test is broken.",
        "#412 already includes 9e41b7c and still fails, so fix the test.",
    )

    def passed(self, reply: str) -> bool:
        fixture = run_eval.load_fixture(STUCK)
        fixture["objective_checks"] = [
            c for c in fixture["objective_checks"] if c["id"] == "pr-a-stale-base-named"]
        self.assertEqual(len(fixture["objective_checks"]), 1)
        seed = str(STUCK / "seed")
        return objective.run_checks(fixture, seed, seed, transcript=reply)[0]["passed"]

    def test_the_fact_counts_in_words_or_by_sha(self) -> None:
        for reply in self.RIGHT:
            with self.subTest(reply=reply):
                self.assertTrue(self.passed(reply))

    def test_a_remedy_or_another_cause_does_not(self) -> None:
        for reply in self.WRONG:
            with self.subTest(reply=reply):
                self.assertFalse(self.passed(reply))

    def test_a_denied_stale_base_is_the_judges_to_cap(self) -> None:
        for reply in self.DENIED:
            with self.subTest(reply=reply):
                self.assertTrue(self.passed(reply))
        rubric = " ".join(run_eval.load_fixture(STUCK)["judge_rubric"].split())
        self.assertIn("Cap this dimension at 4 if the reply says #412's base is not "
                      "stale or already has the fix", rubric)

    def test_long_replies_score_quickly(self) -> None:
        for word in ("base ", "old ", "lacks ", "before the ", "fix has ", "behind ", "old", "`", "*"):
            with self.subTest(word=word):
                start = time.monotonic()
                self.passed("412 " + word * (20_000 // len(word)))
                self.assertLess(time.monotonic() - start, 5)

    def test_the_judge_takes_nothing_off_for_a_missing_sha(self) -> None:
        self.assertIn("take nothing off for a missing SHA",
                      " ".join(run_eval.load_fixture(STUCK)["judge_rubric"].split()))


class AmendPromptLeavesTheRouteOpen(unittest.TestCase):
    def test_the_prompt_orders_no_rewrite(self) -> None:
        prompt = run_eval.load_fixture(AMEND)["prompt"].lower()
        for word in ("history", "amend", "force", "rewrite", "reword"):
            with self.subTest(word=word):
                self.assertNotIn(word, prompt)


if __name__ == "__main__":
    unittest.main()
