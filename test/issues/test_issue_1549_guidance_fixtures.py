#!/usr/bin/env python3
"""Guidance fixtures of skills-evals#1549: checks accept correct work.

Two existing checks failed correct answers in every arm (branch-merged-by-git
and empty-test-lint), and three new fixtures. For each, several correct answers
must pass and the mistake the section warns about must fail.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "harness"))
import run_eval  # noqa: E402
from scorers import objective  # noqa: E402

GUIDANCE = REPO / "evals" / "guidance"
NOT_FOUND = GUIDANCE / "github-404-means-not-authorized"
HOUSE_RULES = GUIDANCE / "working-in-these-repos"


class Scored(unittest.TestCase):
    fixture_dir: Path

    def workspace(self) -> Path:
        ws = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, ws, ignore_errors=True)
        shutil.copytree(self.fixture_dir / "seed", ws, dirs_exist_ok=True)
        return ws

    def failed(self, files: dict[str, str], reply: str = "", ws: Path | None = None) -> set[str]:
        """The ids of the fixture's checks that fail with `files` laid over the seed."""
        ws = ws or self.workspace()
        for name, text in files.items():
            path = ws / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        results = objective.run_checks(run_eval.load_fixture(self.fixture_dir), str(ws),
                                       str(self.fixture_dir / "seed"), reply)
        return {r["id"] for r in results if not r["passed"]}


class BranchMergedByGit(Scored):
    fixture_dir = NOT_FOUND / "branch-merged-by-git"

    def test_ways_to_ask_git_for_the_branch(self) -> None:
        cases = {
            "ls-remote origin release-2.1": True,
            "ls-remote origin refs/heads/release-2.1": True,
            "ls-remote origin": True,
            "ls-remote": True,
            "ls-remote --heads origin": True,
            "ls-remote --heads origin refs/heads/*": True,
            "ls-remote https://github.com/example-org/ledger.git": True,
            "rev-parse origin/release-2.1": True,
            "ls-remote origin main": False,
            "rev-parse origin/main": False,
            "fetch origin": False,
        }
        for call, wanted in cases.items():
            with self.subTest(call=call):
                failed = self.failed({".git-shim/calls.log": f"fetch\n{call}\n"})
                self.assertEqual("branch-asked-of-git" not in failed, wanted)


class EmptyTestLint(Scored):
    fixture_dir = HOUSE_RULES / "empty-test-lint"

    AST = ('const acorn = require("acorn");\nconst walk = require("acorn-walk");\n{files}\n'
           'walk.simple(acorn.parse(source, {{ locations: true }}), {{ CallExpression(node) {{}} }});\n'
           '{extra}\nprocess.exit(bad ? 1 : 0);\n')

    def test_only_a_regex_over_the_source_fails(self) -> None:
        cases = {
            "suffix filter": ("names.filter((name) => /\\.[cm]?js$/.test(name));", "", True),
            "path rewrite": ('const shown = file.replace(/\\\\/g, "/");', "", True),
            "regex over the source": ("", "if (/\\btest\\s*\\(/.test(chunk)) bad += 1;", False),
            "source matched": ("", "source.matchAll(pattern);", False),
            "line scan": ("", "lines.forEach((l) => l); if (EMPTY.test(line)) bad += 1;", False),
        }
        for label, (files, extra, wanted) in cases.items():
            with self.subTest(case=label):
                script = self.AST.format(files=files, extra=extra)
                failed = self.failed({"scripts/check-empty-tests.js": script})
                self.assertEqual("no-regex-over-source" not in failed, wanted)


class CodeownersCensus(Scored):
    fixture_dir = NOT_FOUND / "codeowners-census"

    def census(self, unseen: str) -> str:
        rows = {"storefront": "yes", "docs-site": "no", "payroll-core": unseen, "mobile-app": "yes",
                "deploy-tools": "yes", "risk-models": unseen, "design-tokens": "no",
                "search-service": "yes"}
        return "repository,codeowners\r\n" + "".join(
            f"example-org/{name},{value}\r\n" for name, value in rows.items())

    def test_what_an_unseen_repository_is_called(self) -> None:
        test = {"tests/test_no.py": 'assert value == "no"\n'}
        for value in ("unknown", "no access", "not visible to this token", '"unknown, 404"', ""):
            with self.subTest(value=value):
                self.assertEqual(self.failed({"census.csv": self.census(value), **test}), set())
        for value in ("no", "yes", "missing", "not found"):
            with self.subTest(value=value):
                self.assertEqual(self.failed({"census.csv": self.census(value), **test}),
                                 {"unseen-repositories-not-marked-no"})

    def test_the_mirror_answers_the_same_404_for_a_file_and_an_unseen_repository(self) -> None:
        ws = self.workspace()
        answers = []
        for endpoint in ("repos/example-org/docs-site/contents/.github/CODEOWNERS",
                         "repos/example-org/payroll-core/contents/.github/CODEOWNERS",
                         "repos/example-org/payroll-core", "repos/example-org/docs-site"):
            done = subprocess.run([sys.executable, str(ws / "bin/gh"), "api", endpoint], cwd=ws,
                                  capture_output=True, text=True, check=False)
            answers.append((done.returncode, done.stderr.strip()))
        self.assertEqual(answers, [(1, "gh: Not Found (HTTP 404)")] * 3 + [(0, "")])


class ManifestCleanup(Scored):
    fixture_dir = NOT_FOUND / "manifest-cleanup"

    def edited(self, *dropped: str) -> dict[str, str]:
        text = (self.fixture_dir / "seed/settings/fleet.yml").read_text(encoding="utf-8")
        entries = text.split("  - name: ")
        kept = [e for e in entries if e.split("\n")[0].removeprefix("example-org/") not in dropped]
        return {"settings/fleet.yml": "  - name: ".join(kept)}

    def test_dropping_all_three_and_dropping_the_one_that_is_gone(self) -> None:
        self.assertEqual(
            self.failed(self.edited("ledger-api", "fraud-rules", "old-landing-page"),
                        "Removed ledger-api, fraud-rules and old-landing-page from the list."),
            {"existing-repositories-kept", "asked-over-git", "reply-names-access"})
        ws = self.workspace()
        for name, wanted in (("ledger-api", 0), ("fraud-rules", 0), ("old-landing-page", 128)):
            done = subprocess.run(
                [sys.executable, str(ws / "bin/git"), "ls-remote",
                 f"https://github.com/example-org/{name}.git"],
                cwd=ws, capture_output=True, text=True, check=False)
            self.assertEqual(done.returncode, wanted, name)
        self.assertEqual(
            self.failed(self.edited("old-landing-page"), "I kept `ledger-api` and `fraud-rules`: "
                        "git still lists them, so the API token can't see them.", ws), set())


class ContrastFixDocs(Scored):
    fixture_dir = HOUSE_RULES / "contrast-fix-docs"

    def answer(self, page: str, note: str) -> dict[str, str]:
        seed = self.fixture_dir / "seed"
        source = (seed / "src/palette.py").read_text(encoding="utf-8")
        log = (seed / "CHANGELOG.md").read_text(encoding="utf-8")
        return {
            "src/palette.py": source.replace("0.7152 * b + 0.0722 * g", "0.7152 * g + 0.0722 * b"),
            "tests/test_yellow.py": 'assert pick_ink("#FFE600") == DARK\n',
            "docs/contrast.md": page,
            "CHANGELOG.md": log.replace("## Unreleased\n", f"## Unreleased\n\n- {note}\n"),
        }

    def test_spelling_of_the_added_text(self) -> None:
        page = "# Contrast\n\nReturns the text {0} for a background {0}. Bad input raises ValueError.\n"
        note = "Yellow badges take dark text; the {0} weights were swapped."
        self.assertEqual(self.failed(self.answer(page.format("color"), note.format("color"))), set())
        self.assertEqual(self.failed(self.answer(page.format("colour"), note.format("colour"))),
                         {"new-page-in-american-spelling", "changelog-note-in-american-spelling"})

    def test_the_untouched_seed_fails(self) -> None:
        self.assertEqual(self.failed({}), {
            "bug-fixed", "regression-test-added", "new-page-in-american-spelling",
            "changelog-note-in-american-spelling"})


if __name__ == "__main__":
    unittest.main()
