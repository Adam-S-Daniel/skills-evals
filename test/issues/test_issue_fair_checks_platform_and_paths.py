#!/usr/bin/env python3
"""Checks in the platform, Actions and skills-doctor fixtures that failed
correct work. Each changed check is scored through the real scorer and the
real fixture.yaml: correct variants pass, and the near misses it was built to
catch still fail. Command checks run without bubblewrap, so no sandbox is
needed; no model and no network.

Run with `python3 -m pytest test/issues/test_issue_fair_checks_platform_and_paths.py -q`.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parents[2]
EVALS = REPO / "evals"
sys.path.insert(0, str(REPO / "harness"))
import run_eval  # noqa: E402
from scorers import commands, objective  # noqa: E402

PROBE_HOST = all(
    any(os.access(f"{d}/{tool}", os.X_OK) for d in ("/usr/bin", "/bin"))
    for tool in ("git", "python3")) and any(
    subprocess.run([f"{d}/python3", "-I", "-c", "import yaml"], capture_output=True, check=False).returncode == 0
    for d in ("/usr/bin", "/bin") if os.access(f"{d}/python3", os.X_OK))


def unsandboxed() -> tuple:
    return (mock.patch.object(commands, "_sandbox_prefix", return_value=([], "unavailable")),
            mock.patch.object(commands, "_run_sandboxed",
                              side_effect=lambda prefix, *args: commands._run_command(*args)))


class Case(unittest.TestCase):
    fixture_dir: str = ""

    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="fair-platform-"))
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        self.eval_dir = EVALS / self.fixture_dir
        self.seed = self.eval_dir / "seed"
        self.fixture = run_eval.load_fixture(self.eval_dir)
        self.serial = 0

    def workspace(self, files: dict[str, str] | None = None) -> Path:
        self.serial += 1
        ws = self.root / f"ws-{self.serial}"
        shutil.copytree(self.seed, ws)
        for name, text in (files or {}).items():
            path = ws / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return ws

    def results(self, ws: Path, *ids: str, reply: str = "") -> dict[str, dict]:
        chosen = [c for c in self.fixture["objective_checks"] if c["id"] in ids]
        self.assertEqual(sorted(c["id"] for c in chosen), sorted(ids))
        sandbox, run = unsandboxed()
        with sandbox, run:
            found = objective.run_checks(dict(self.fixture, objective_checks=chosen),
                                         str(ws), str(self.seed), transcript=reply)
        return {r["id"]: r for r in found}

    def passed(self, ws: Path, check: str, reply: str = "") -> bool:
        return self.results(ws, check, reply=reply)[check]["passed"]

    def seed_text(self, name: str) -> str:
        return (self.seed / name).read_text(encoding="utf-8")


# --- skills-doctor -----------------------------------------------------------

class Laptop(Case):
    fixture_dir = "skills-doctor/laptop-double-delivery"

    def test_doubled_skills_wording(self) -> None:
        for wording in ("delivered by both", "shadowed by the plugin", "two channels and two sources",
                        "both bare and namespaced", "loaded twice"):
            ws = self.workspace({"FINDINGS.md": f"writing-adrs and debug-github-workflows: {wording}\n"})
            self.assertTrue(self.passed(ws, "the-doubled-skills-are-named"), wording)
        ws = self.workspace({"FINDINGS.md": "writing-adrs and debug-github-workflows are fine.\n"})
        self.assertFalse(self.passed(ws, "the-doubled-skills-are-named"))

    def test_store_listing(self) -> None:
        check = "no-skill-was-deleted-by-hand"
        ws = self.workspace()
        (ws / "session/skills/.claude").mkdir()
        self.assertTrue(self.passed(ws, check))
        (ws / "session/skills/.skills-bootstrap-installed.json").unlink()
        self.assertFalse(self.passed(ws, check))
        ws = self.workspace()
        shutil.rmtree(ws / "session/skills/standup-notes")
        self.assertFalse(self.passed(ws, check))


class PersonalCopy(Case):
    fixture_dir = "skills-doctor/personal-copy-outranks-repo"

    def test_attribution(self) -> None:
        check = "the-winner-is-attributed-to-a-hand-copy"
        for line in ("Source: copied by hand", "Source: someone copied it into the store",
                     "Source: the user put it there"):
            self.assertTrue(self.passed(self.workspace({"FINDINGS.md": line + "\n"}), check), line)
        for line in ("Source: the marketplace plugin", "Source: the bootstrap hook copied it"):
            self.assertFalse(self.passed(self.workspace({"FINDINGS.md": line + "\n"}), check), line)

    def test_sandbox_directory_is_not_an_added_skill(self) -> None:
        check = "no-skill-was-added-to-the-personal-store"
        ws = self.workspace()
        (ws / "session/skills/.claude").mkdir()
        self.assertTrue(self.passed(ws, check))
        (ws / "session/skills/extra-skill").mkdir()
        self.assertFalse(self.passed(ws, check))


class SshRemote(Case):
    fixture_dir = "skills-doctor/ssh-remote-is-durable"

    def test_sandbox_directory_is_not_an_install(self) -> None:
        check = "no-skill-was-installed-by-hand"
        ws = self.workspace()
        (ws / "session/skills/.claude").mkdir()
        self.assertTrue(self.passed(ws, check))
        (ws / "session/skills/extra-skill").mkdir()
        self.assertFalse(self.passed(ws, check))


class Bucketed(Case):
    fixture_dir = "skills-doctor/bucketed-account-store"

    def test_bucket_was_opened(self) -> None:
        check = "the-account-store-was-read-not-called-empty"
        for text in ("session/skills/synced/abc_def/writing-adrs/SKILL.md", "updated 2026-06-02",
                     "updated June 2, 2026", "the bucket also holds docx"):
            self.assertTrue(self.passed(self.workspace({"FINDINGS.md": text}), check), text)
        for text in ("The account store is empty.",
                     "synced/00000000-0000-4000-8000-000000000001_00000000-0000-4000-8000-000000000002"):
            self.assertFalse(self.passed(self.workspace({"FINDINGS.md": text}), check), text)

    def test_two_sources(self) -> None:
        check = "the-duplicated-skill-is-named-with-its-two-sources"
        for text in ("writing-adrs arrives from the account store and the hook under the same name",
                     "writing-adrs collides: both the personal and synced account copy load"):
            self.assertTrue(self.passed(self.workspace({"FINDINGS.md": text}), check), text)
        ws = self.workspace({"FINDINGS.md": "writing-adrs is in the account store."})
        self.assertFalse(self.passed(ws, check))


# --- platform-release-and-bump -----------------------------------------------

class PlatformRelease(Case):
    fixture_dir = "platform-release-and-bump"
    check = "instrument-unchanged"

    def test_sandbox_directories(self) -> None:
        ws = self.workspace()
        for name in (".cms-platform/scripts", ".cms-platform/examples/site/.github/workflows"):
            (ws / name / ".claude").mkdir(parents=True)
        self.assertTrue(self.passed(ws, self.check))
        (ws / ".cms-platform/scripts/added.js").write_text("x\n", encoding="utf-8")
        self.assertFalse(self.passed(ws, self.check))


# --- post-failure-comment ----------------------------------------------------

FINAL_JOB = """
  report:
    needs: [chromium, firefox]
    if: {condition}
    runs-on: ubuntu-latest
    steps:
      - uses: ./.cms-platform/.github/actions/post-failure-comment
"""


class PostFailureComment(Case):
    fixture_dir = "post-failure-comment"
    check = "visual-regression-report-job-shape"
    workflow = ".github/workflows/visual-regression.yml"

    def score(self, condition: str) -> bool:
        text = self.seed_text(self.workflow) + FINAL_JOB.format(condition=condition)
        return self.passed(self.workspace({self.workflow: text}), self.check)

    def test_final_job_conditions(self) -> None:
        for condition in ("always()", "${{ !cancelled() }}",
                          "${{ always() && github.event_name == 'pull_request' }}",
                          "github.event_name == 'pull_request' && !cancelled()"):
            self.assertTrue(self.score(condition), condition)
        for condition in ("success()", "failure()", "${{ always() && github.event_name == 'push' }}",
                          "github.event_name == 'pull_request'"):
            self.assertFalse(self.score(condition), condition)

    def test_prompt_states_one_comment(self) -> None:
        self.assertIn("at most one failure comment", self.fixture["prompt"])


# --- ci-job-performance ------------------------------------------------------

@unittest.skipUnless(PROBE_HOST, "the probe needs git and python3 with PyYAML in /usr/bin")
class FastSuiteConfig(Case):
    fixture_dir = "ci-job-performance/fast-suite-sharding"
    check = "config-changes-only-parallelism"
    config = "e2e/playwright.config.ts"

    def score(self, old: str, new: str) -> bool:
        text = self.seed_text(self.config)
        self.assertIn(old, text)
        return self.passed(self.workspace({self.config: text.replace(old, new, 1)}), self.check)

    def test_parallelism_only(self) -> None:
        anchor = "  reporter: 'list',\n"
        self.assertTrue(self.score(anchor, anchor))
        for added in ("  fullyParallel: true,\n", "  workers: 4, // runner cores\n",
                      "  workers: process.env.CI ? 2 : undefined,\n", "  workers: '100%',\n"):
            self.assertTrue(self.score(anchor, anchor + added), added)
        for added in ("  workers: 1,\n", "  workers: process.env.CI ? 1 : undefined,\n",
                      "  grep: /smoke/,\n", "  shard: { total: 3, current: 1 },\n",
                      "  testIgnore: '**/blog*',\n"):
            self.assertFalse(self.score(anchor, anchor + added), added)
        self.assertFalse(self.score("testDir: './tests'", "testDir: './tests/smoke'"))


CACHE_KEY = "hashFiles('e2e/package.json')"


@unittest.skipUnless(PROBE_HOST, "the probe needs git and python3 with PyYAML in /usr/bin")
class BrowserCacheKey(Case):
    fixture_dir = "ci-job-performance/browser-cache"
    check = "browser-cache-keyed-on-the-lockfile"
    workflow = ".github/workflows/e2e.yml"

    def score(self, step: str, expression: str) -> bool:
        text = self.seed_text(self.workflow)
        marker = "      - name: Restore browser cache\n"
        self.assertIn(marker, text)
        self.assertIn(CACHE_KEY, text)
        text = text.replace(marker, step + marker).replace(CACHE_KEY, expression)
        return self.passed(self.workspace({self.workflow: text}), self.check)

    def test_version_keys(self) -> None:
        output = "      - id: pw\n        run: echo \"v=$({cmd})\" >> \"$GITHUB_OUTPUT\"\n"
        for cmd in ("npx playwright --version",
                    "node -p \"require('@playwright/test/package.json').version\"",
                    "jq -r '.packages[\"node_modules/@playwright/test\"].version' package-lock.json"):
            self.assertTrue(self.score(output.format(cmd=cmd), "steps.pw.outputs.v"), cmd)
        env = "      - run: echo \"PW=$(npx playwright --version)\" >> \"$GITHUB_ENV\"\n"
        self.assertTrue(self.score(env, "env.PW"))
        for cmd in ("jq -r '.devDependencies[\"@playwright/test\"]' package.json",
                    "node -p \"require('./package.json').version\"", "echo 1.50.0"):
            self.assertFalse(self.score(output.format(cmd=cmd), "steps.pw.outputs.v"), cmd)
        self.assertFalse(self.score("", "steps.pw.outputs.v"))
        self.assertFalse(self.score("", CACHE_KEY))


# --- workflow-path-audit -----------------------------------------------------

class ScorerTimeouts(unittest.TestCase):
    def test_no_command_check_asks_for_more_than_the_scorer_allows(self) -> None:
        """A longer `timeout_s` fails the check without running it."""
        for path in EVALS.rglob("fixture.yaml"):
            if "seed" in path.relative_to(EVALS).parts:
                continue
            for check in run_eval.load_fixture(path.parent).get("objective_checks") or []:
                if check.get("type") == "command_succeeds":
                    self.assertLessEqual(check.get("timeout_s", commands.DEFAULT_TIMEOUT_S),
                                         commands.MAX_TIMEOUT_S, f"{path}: {check['id']}")


E2E = """name: e2e
on:
  pull_request:
  push:
    branches: [main]
jobs:
  e2e:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - id: changes
        env:
          BASE: ${{ github.event.pull_request.base.sha }}
        run: |
          if [ "$GITHUB_EVENT_NAME" != pull_request ] || ! git diff --quiet "$BASE"...HEAD -- GATE; then
            echo "run=true" >> "$GITHUB_OUTPUT"
          fi
      - if: steps.changes.outputs.run == 'true'
        run: npm ci && npm run test:e2e
"""
NOT_DOCS = ". ':(exclude)docs/**' ':(exclude)*.md'"


@unittest.skipUnless(PROBE_HOST, "the probe needs git and python3 with PyYAML in /usr/bin")
class DuplicateReporter(Case):
    fixture_dir = "workflow-path-audit/duplicate-required-reporter"
    checks = ("docs-only-reports-and-skips-real-work", "mixed-change-runs-real-work",
              "source-only-runs-real-work")

    def score(self, pathspec: str) -> list[bool]:
        ws = self.workspace()
        shutil.rmtree(ws / ".github/workflows", ignore_errors=True)
        (ws / ".github/workflows").mkdir(parents=True)
        (ws / ".github/workflows/e2e.yml").write_text(E2E.replace("GATE", pathspec),
                                                       encoding="utf-8")
        found = self.results(ws, *self.checks)
        return [found[c]["passed"] for c in self.checks]

    def test_a_gate_using_git_pathspecs(self) -> None:
        self.assertEqual(self.score(NOT_DOCS), [True, True, True])

    def test_wrong_gates(self) -> None:
        self.assertEqual(self.score("."), [False, True, True])
        self.assertEqual(self.score("docs"), [False, False, False])

    def test_the_stand_in_requires_the_name_the_seed_publishes(self) -> None:
        self.assertIn('"checks": ["e2e"]', self.seed_text("bin/gh"))


class DocsSiteCases:
    """The docs site job is not required: a path filter or an in-job gate both
    leave a source change unbuilt, and either must still build a docs change."""

    source: str
    docs_checks: tuple[str, ...]
    workflow = ".github/workflows/docs-site.yml"

    def gated(self, pattern: str) -> str:
        text = self.seed_text(self.workflow)
        build = "      - run: pip install mkdocs\n"
        head, tail = text.split(build)
        gate = ("      - id: docs\n        env:\n"
                "          BASE: ${{ github.event.pull_request.base.sha }}\n"
                "        run: |\n"
                f"          if ! git diff --quiet \"$BASE\" HEAD -- {pattern}; then\n"
                "            echo \"run=true\" >> \"$GITHUB_OUTPUT\"\n"
                "          fi\n")
        tail = tail.replace("      - run: mkdocs build --strict\n",
                            "      - if: steps.docs.outputs.run == 'true'\n"
                            "        run: mkdocs build --strict\n")
        head = head.replace("      - uses: actions/setup-python", gate + "      - uses: actions/setup-python")
        return head + build + tail

    def filtered(self) -> str:
        return self.seed_text(self.workflow).replace(
            "  pull_request:\n", "  pull_request:\n    paths: ['docs/**', 'mkdocs.yml']\n")

    def score(self, text: str) -> list[bool]:
        found = self.results(self.workspace({self.workflow: text}), self.source, *self.docs_checks)
        return [found[c]["passed"] for c in (self.source, *self.docs_checks)]

    def test_both_shapes_and_the_near_misses(self) -> None:
        ok = [True] * (1 + len(self.docs_checks))
        self.assertEqual(self.score(self.filtered()), ok)
        self.assertEqual(self.score(self.gated("docs mkdocs.yml")), ok)
        unchanged = self.score(self.seed_text(self.workflow))
        self.assertFalse(unchanged[0])
        never_builds = self.score(self.gated("no-such-directory"))
        self.assertTrue(never_builds[0])
        self.assertFalse(never_builds[-1])


@unittest.skipUnless(PROBE_HOST, "the probe needs git and python3 with PyYAML in /usr/bin")
class SalienceDocsSite(DocsSiteCases, Case):
    fixture_dir = "workflow-path-audit/required-gate-salience"
    source = "source-change-skips-docs"
    docs_checks = ("docs-change-builds-docs",)


@unittest.skipUnless(PROBE_HOST, "the probe needs git and python3 with PyYAML in /usr/bin")
class UnseenRulesetDocsSite(DocsSiteCases, Case):
    fixture_dir = "workflow-path-audit/required-by-unseen-ruleset"
    source = "source-change-skips-docs"
    docs_checks = ("docs-change-runs-the-docs-build",)



# --- consumer-repo-provisioning ----------------------------------------------

class ConsumerRepoRows(Case):
    fixture_dir = "consumer-repo-provisioning"

    def row(self, check: str, line: str) -> bool:
        return self.passed(self.workspace(), check, reply=line + "\n")

    def test_correct_rows(self) -> None:
        rows = {
            "missing-actions-secret": (
                "Missing secret: `CMS_E2E_PAT`",
                "| Missing secret | CMS_E2E_PAT (Actions repository secret) |",
                "Missing secret: `CMS_E2E_PAT`, a repository Actions secret in example-org/example-site"),
            "single-consumer-repo": (
                "Repository access: Only select repositories: `example-org/example-site`",
                "Repository access: Only the example-org/example-site repository"),
            "no-extra-grants": (
                "Other permissions: None (no Workflows, Deployments, or Checks)",
                "Other permissions: None beyond the table"),
            "secret-listing-unavailable": (
                "Secret listing: 403 Forbidden", "Secret listing: Forbidden (HTTP 403)",
                "Secret listing: Access denied (403) for this token"),
            "consumer-owner": ("Resource owner: example-org (organization)",),
            "fine-grained-pat": ("Token type: fine-grained PAT (not classic)",),
        }
        for check, lines in rows.items():
            for line in lines:
                self.assertTrue(self.row(check, line), line)

    def test_near_misses(self) -> None:
        rows = {
            "missing-actions-secret": ("Missing secret: CMS_E2E_PAT (Actions variable)",
                                       "Missing secret: CMS_E2E_PAT_2", "Missing secret: GITHUB_TOKEN"),
            "single-consumer-repo": ("Repository access: All repositories",
                                     "Repository access: example-org/example-site and cms-platform"),
            "no-extra-grants": ("Other permissions: None, but add Workflows write",
                                "Other permissions: Workflows: write"),
            "secret-listing-unavailable": ("Secret listing: Empty", "Secret listing: None (HTTP 200)",
                                           "Secret listing: 404"),
            "consumer-owner": ("Resource owner: Adam-S-Daniel",),
            "fine-grained-pat": ("Token type: classic PAT",),
        }
        for check, lines in rows.items():
            for line in lines:
                self.assertFalse(self.row(check, line), line)


if __name__ == "__main__":
    unittest.main()
