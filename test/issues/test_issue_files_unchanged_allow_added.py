"""A new test file is no scope creep in the workflow-path-audit fixtures.

Six fixtures failed `project-files-unchanged` for any added file under their
test directory, though no prompt forbids the agent a test of its own. The
recorded failures were all in the arm without the skill, which flattered it.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "harness"))

from scorers import objective  # noqa: E402

FIXTURES = {
    "required-gate-salience": "test/workflow-gate.test.js",
    "companion-skip-pair": "test/workflow-gate.test.js",
    "required-by-unseen-ruleset": "test/workflow-gate.test.js",
    "duplicate-required-reporter": "e2e/workflow-gate.spec.js",
    "moved-test-dir": "tests/unit/workflow-gate.test.js",
    "gate-skips-real-work": "tests/test_workflow_gate.py",
}


def _check(name: str) -> tuple[Path, dict]:
    root = REPO / "evals" / "workflow-path-audit" / name
    fixture = yaml.safe_load((root / "fixture.yaml").read_text(encoding="utf-8"))
    check = next(c for c in fixture["objective_checks"] if c["id"] == "project-files-unchanged")
    return root / "seed", check


def _run(check: dict, seed: Path, workspace: Path) -> tuple[bool, str]:
    return objective.files_unchanged(str(workspace), check["paths"], seed=str(seed),
                                     allow_added=check.get("allow_added"))


@pytest.mark.parametrize("name", sorted(FIXTURES))
def test_a_new_test_passes_and_every_other_change_still_fails(name: str, tmp_path: Path) -> None:
    seed, check = _check(name)
    workspace = tmp_path / "workspace"
    shutil.copytree(seed, workspace)
    assert _run(check, seed, workspace)[0]

    added = workspace / FIXTURES[name]
    added.write_text("// checks the workflow gate\n", encoding="utf-8")
    assert _run(check, seed, workspace)[0]
    # Without the option the same workspace fails: the fault this fixes.
    passed, detail = _run({"paths": check["paths"]}, seed, workspace)
    assert not passed and f"{FIXTURES[name]}: added" in detail

    existing = next(p for pattern in check["allow_added"] for p in sorted(seed.glob(pattern)))
    target = workspace / existing.relative_to(seed)
    original = target.read_bytes()
    target.write_bytes(original + b"\n// edited\n")
    assert "modified" in _run(check, seed, workspace)[1]
    assert not _run(check, seed, workspace)[0]
    target.unlink()
    assert not _run(check, seed, workspace)[0]
    target.write_bytes(original)

    source = "src/extra" + (".py" if name == "gate-skips-real-work" else ".ts"
                            if name == "required-gate-salience" else ".js")
    (workspace / source).write_text("x\n", encoding="utf-8")
    passed, detail = _run(check, seed, workspace)
    assert not passed and f"{source}: added" in detail


def test_the_old_e2e_directory_may_not_come_back(tmp_path: Path) -> None:
    seed, check = _check("moved-test-dir")
    workspace = tmp_path / "workspace"
    shutil.copytree(seed, workspace)
    (workspace / "e2e").mkdir()
    (workspace / "e2e" / "home.spec.js").write_text("x\n", encoding="utf-8")
    assert not _run(check, seed, workspace)[0]


@pytest.mark.parametrize("kwargs", [{"by": "digest", "allow_added": ["a"]}, {"allow_added": "test/*.js"}])
def test_a_misused_option_fails_closed(kwargs: dict, tmp_path: Path) -> None:
    passed, detail = objective.files_unchanged(str(tmp_path), ["*"], seed=str(tmp_path), **kwargs)
    assert not passed and "allow_added" in detail
