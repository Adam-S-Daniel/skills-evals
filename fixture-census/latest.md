# Skill eval coverage census

| Registry | Skills | Covered | Skipped | GAP |
|---|---:|---:|---:|---:|
| adam-agentskills | 27 | 19 | 8 | 0 |
| cms-platform | 9 | 7 | 2 | 0 |
| adamdaniel.ai | 1 | 1 | 0 | 0 |
| adam-agentskills-private | 3 | 1 | 0 | 2 |
| **Total** | 40 | 28 | 10 | 2 |

## adam-agentskills

| Bundle | Skill | Status | Fixtures | Reason |
|---|---|---|---:|---|
| adam-anything-anywhere | finding-unknowns | covered | 1 |  |
| adam-anything-anywhere | scheduled-task-setup | covered | 5 |  |
| adam-anything-anywhere | writing-adrs | covered | 7 |  |
| adam-coding-anywhere | audit-by-tracing | covered | 1 |  |
| adam-coding-anywhere | ci-job-performance | covered | 5 |  |
| adam-coding-anywhere | disarm-inherited-reach | covered | 3 |  |
| adam-coding-anywhere | fan-out-triage | covered | 5 |  |
| adam-coding-anywhere | github-actions-repo-settings | covered | 4 |  |
| adam-coding-anywhere | pinning-github-actions | covered | 2 |  |
| adam-coding-anywhere | red-ci-adamdaniel-ai | covered | 6 |  |
| adam-coding-anywhere | review-bash-ci-reliability | covered | 7 |  |
| adam-coding-anywhere | skills-doctor | covered | 5 |  |
| adam-coding-anywhere | vendor-release-impact-issues | covered | 5 |  |
| adam-coding-anywhere | workflow-path-audit | covered | 9 |  |
| adam-coding-local | budgeting-experiment-and-eval-runs | skipped | 0 | new on 2026-12-08, so no use is recorded yet, and it is in the local-only adam-coding-local plugin, so no cloud session loads it. Its surface is a folder holding usage.json and config.json plus a \`claude\` binary on PATH, which a fixture can fake cheaply, so reopen it once the census shows use; the tool&#x27;s own unit tests cover its meter and registration logic meanwhile |
| adam-coding-local | launch-top-level-claude-session | covered | 4 |  |
| adam-coding-local | migrate-claude-memory | skipped | 0 | rechecked 2026-11-25, holds on criterion 1 only: the 2026-11-25 local census (3002 sessions from 2026-10-05) counts no use, and the skill is in the local-only adam-coding-local plugin, so no cloud session loads it; its last recorded use is the week of 2026-09-21. Its surface is Bash over ~/.claude/projects, which a fake HOME can stand in for, so reopen it if use grows |
| adam-coding-local | sync-cc-settings-between-wsl-and-windows | skipped | 0 | rechecked 2026-11-18, holds: fails criterion 1 (no recorded local use since 2026-09-14; the 2026-11-18 local census, from 2026-09-28, still counts none) and criterion 3 (needs Windows PowerShell 7 and the WSL UNC share, which a fixture cannot fake cheaply) |
| adam-coding-local | tool-powershell | covered | 8 |  |
| adam-coding-local | windows-elevation-from-wsl | covered | 1 |  |
| adam-non-coding-local | add-from-address | skipped | 0 | rechecked 2026-12-02, holds: fails criterion 3 (it still dispatches a workflow in the fastmail-actions repository that edits a real Fastmail account&#x27;s sending identities with a real API token; a hermetic fixture cannot exercise it) and criterion 1 (no recorded local use since 2026-09-14; the 2026-12-02 local census, 2941 sessions from 2026-10-12, counts none, and the local-only adam-non-coding-local plugin reaches no cloud session) |
| adam-non-coding-local | add-received-from-addresses | skipped | 0 | rechecked 2026-11-10, holds: fails criterion 3 (it still dispatches a workflow in the fastmail-actions repository that scans a real Fastmail mailbox and adds sending identities with a real API token; a hermetic fixture cannot exercise it) and criterion 1 (no recorded use, local since 2026-09-21 or cloud since 2026-11-02) |
| adam-non-coding-local | compare-pdfpairs | skipped | 0 | rechecked 2026-11-25, holds on criterion 1 only: no recorded local use since 2026-09-14 (the 2026-11-25 local census, 3002 sessions from 2026-10-05, still counts none), and it is in the local-only adam-non-coding-local plugin. Its surface (PowerShell 7 and poppler over a folder of PDFs) can be faked in a container, so reopen it if it is used |
| adam-non-coding-local | fastmail | skipped | 0 | rechecked 2026-12-02, holds: fails criterion 3 (credentialed live service; a fixture may not carry real accounts, and a faked Fastmail is a harness project of its own, still unbuilt) and criterion 1 (the 2026-12-02 local census, 2941 sessions from 2026-10-12, counts no use; the skill is in the local-only adam-non-coding-local plugin, so no cloud session loads it; its last recorded use is the week of 2026-09-14) |
| adam-non-coding-local | ocr-pdfs | skipped | 0 | rechecked 2026-11-25, holds on criterion 1 only: no recorded local use since 2026-09-14 (the 2026-11-25 local census, 3002 sessions from 2026-10-05, still counts none), and it is in the local-only adam-non-coding-local plugin. The machine-bound reason no longer fits: the skill calls the OCRmyPDF CLI directly, which a container can run, so reopen it if it is used |
| adam-non-coding-local | pdf-ocr-audit | covered | 1 |  |
| adam-non-coding-local | rename-pdfs | covered | 1 |  |

## cms-platform

| Bundle | Skill | Status | Fixtures | Reason |
|---|---|---|---:|---|
|  | admin-config-render | covered | 1 |  |
|  | aws-bootstrap | skipped | 0 | rechecked 2026-11-07, holds: fails criterion 3 (the procedure acts on live AWS with real credentials, which a hermetic fixture cannot score) and criterion 2 (its failure mode, staleness, is now checked by cms-platform&#x27;s e2e/skill-references-fresh.test.js and adam-agentskills&#x27; scheduled scripts/check\_skill\_freshness.py); no recorded use, local since 2026-09-14 or cloud since 2026-11-02. Rechecked 2026-12-09, holds: SKILL.md still requires the AWS CLI with live credentials, both freshness checks are still present (cms-platform 6bcb28c, adam-agentskills 30bd7f5), and the 2026-12-09 local census (1530 sessions from 2026-10-19) tracks it by name and counts no use; it is in usage-unknown.yml, so cloud use is not counted |
|  | browser-testing | covered | 1 |  |
|  | ci-watcher-loops | covered | 1 |  |
|  | code-quality | covered | 1 |  |
|  | editorial-label-audit | covered | 1 |  |
|  | platform-release-and-bump | covered | 1 |  |
|  | post-failure-comment | covered | 1 |  |
|  | preview-environments | skipped | 0 | rechecked 2026-11-07, holds: fails criterion 3 (the procedure acts on live AWS with real credentials, which a hermetic fixture cannot score) and criterion 2 (its failure mode, staleness, is now checked by cms-platform&#x27;s e2e/skill-references-fresh.test.js and adam-agentskills&#x27; scheduled scripts/check\_skill\_freshness.py); no recorded use, local since 2026-09-14 or cloud since 2026-11-02. Rechecked 2026-12-09, holds: SKILL.md still requires the AWS CLI with live credentials, both freshness checks are still present (cms-platform 6bcb28c, adam-agentskills 30bd7f5), and the 2026-12-09 local census (1530 sessions from 2026-10-19) tracks it by name and counts no use; it is in usage-unknown.yml, so cloud use is not counted |

## adamdaniel.ai

| Bundle | Skill | Status | Fixtures | Reason |
|---|---|---|---:|---|
|  | embeddable-tool-pages | covered | 1 |  |

## adam-agentskills-private

Skill names withheld for this private registry; counts above. `--include-private-names` lists them.

## Problems

None.

## Paused as removed

Fixtures whose skill is gone from its registry, kept by the eval scope pass. Not a failure; a renamed skill shows here too.

- cms-platform `cms-stuck-pr-triage`: 1 fixture(s)
- cms-platform `consumer-repo-provisioning`: 1 fixture(s)
- cms-platform `github-actions-sha-pinning`: 1 fixture(s)

## Fixture metadata readiness

- Fixtures: 212; draft: 11.
- Context declared: 95; missing: 117; guidance unproven: 0.
- Paired context delivery verified: no. These counts validate metadata only; ADR 0012 currently resolves context without delivering it to either arm.
