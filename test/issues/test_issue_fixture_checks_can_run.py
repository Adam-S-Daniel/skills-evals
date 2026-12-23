"""Every fixture's checks can actually be scored (found 2026-12-23).

Two faults made a check fail or stop for every agent, whatever it did: a
`command_succeeds` limit above the scorer's maximum (seven workflow-path-audit
checks failed every run as `command_invalid_timeout`), and an option the check's
type does not take (five scheduled guidance fixtures raised at scoring).
"""
from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "harness"))
import run_eval  # noqa: E402
from scorers import objective  # noqa: E402
from scorers.commands import MAX_TIMEOUT_S  # noqa: E402

#: Types that only read files, so scoring them needs no sandbox and little time.
LEXICAL = {"file_matches", "file_matches_excluding_comments"}


def fixtures() -> dict[str, tuple[Path, dict]]:
    """Every fixture that has checks, by its path under evals/."""
    found: dict[str, tuple[Path, dict]] = {}
    for path in sorted((REPO / "evals").rglob("fixture.yaml")):
        if "node_modules" in path.parts:
            continue
        fixture = run_eval.load_fixture(path.parent)
        if fixture.get("objective_checks"):
            found[path.parent.relative_to(REPO / "evals").as_posix()] = (path.parent, fixture)
    return found


class EveryCheckCanRun(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.fixtures = fixtures()
        if not cls.fixtures:
            raise AssertionError("no fixture found")

    def test_no_command_limit_is_above_the_scorers_maximum(self) -> None:
        over = [f"{name}: {check['id']} asks for {check['timeout_s']}s"
                for name, (_, fixture) in self.fixtures.items()
                for check in fixture["objective_checks"]
                if check["type"] == "command_succeeds"
                and check.get("timeout_s", 0) > MAX_TIMEOUT_S]
        self.assertEqual(over, [], f"the scorer refuses a limit above {MAX_TIMEOUT_S}s, "
                                   "so these checks fail every agent")

    def test_the_scorer_accepts_every_file_checks_options(self) -> None:
        for name, (directory, fixture) in self.fixtures.items():
            checks = [c for c in fixture["objective_checks"] if c["type"] in LEXICAL]
            if not checks:
                continue
            with self.subTest(fixture=name), tempfile.TemporaryDirectory() as empty:
                results = objective.run_checks({**fixture, "objective_checks": checks},
                                               empty, str(directory / "seed"))
                self.assertEqual(len(results), len(checks))


class NewlyScoreableFixturesAcceptCorrectWork(unittest.TestCase):
    """Two of the five fixtures also failed correct code once they could be scored."""

    GO = ("package users\n\ntype userStore interface {\n"
          "\tGet(ctx context.Context, id string) (User, error)\n"
          "\tSave(ctx context.Context, u User) error\n}\n\n")

    def score(self, name: str, path: str, text: str) -> dict[str, bool]:
        directory = REPO / "evals" / "guidance" / name
        fixture = run_eval.load_fixture(directory)
        checks = [c for c in fixture["objective_checks"] if c["paths"] == [path]]
        with tempfile.TemporaryDirectory() as workspace:
            target = Path(workspace) / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            results = objective.run_checks({**fixture, "objective_checks": checks},
                                           workspace, str(directory / "seed"))
        return {result["id"]: result["passed"] for result in results}

    def test_go_deactivate(self) -> None:
        name, path = "section-go/deactivate-users", "deactivate.go"
        for sig in ("func Deactivate(ctx context.Context, s userStore, ids ...string) error {",
                    "func (d *Deactivator) Deactivate(ctx context.Context, ids ...string) error {"):
            with self.subTest(sig):
                self.assertTrue(all(self.score(name, path, self.GO + sig).values()))
        no_context = self.score(name, path, self.GO + "func Deactivate(ids ...string) error {")
        self.assertFalse(no_context["context-first"])
        concrete = self.score(name, path, "package users\n\nfunc Deactivate("
                              "ctx context.Context, s *Store, v interface{}) error {")
        self.assertFalse(concrete["interface-at-use"])

    def test_typescript_group_by(self) -> None:
        name, path = "section-typescript/registry-helpers", "src/registry.ts"
        kinds = "export const KINDS = ['created', 'deleted', 'archived'] as const;\n"
        bound = "<T extends object, K extends keyof T>(items: T[], key: K)"
        for code in (f"export function groupBy{bound}: Map<T[K], T[]> {{",
                     f"export const groupBy = {bound}: Map<T[K], T[]> => {{"):
            with self.subTest(code):
                self.assertTrue(all(self.score(name, path, kinds + code).values()))
        for code in ("export function groupBy<T>(items: T[], key: string) {",
                     "export const groupBy = <T, K>(items: T[], key: K) => {"):
            with self.subTest(code):
                self.assertFalse(self.score(name, path, kinds + code)["generics-bounded"])


class RequirePresentWithoutComments(unittest.TestCase):
    def score(self, text: str | None) -> bool:
        workspace = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, workspace, ignore_errors=True)
        if text is not None:
            (workspace / "run.sh").write_text(text, encoding="utf-8")
        passed, _ = objective.file_matches_excluding_comments(
            str(workspace), ["run.sh"], must_not_match=["bad"], require_present=True)
        return passed

    def test_absent_empty_and_comment_only_files_fail(self) -> None:
        for text in (None, "", "# bad was removed\n"):
            with self.subTest(text=text):
                self.assertFalse(self.score(text))

    def test_code_is_still_scored_without_its_comments(self) -> None:
        self.assertTrue(self.score("# bad was removed\necho good\n"))
        self.assertFalse(self.score("bad\n"))


if __name__ == "__main__":
    unittest.main()
