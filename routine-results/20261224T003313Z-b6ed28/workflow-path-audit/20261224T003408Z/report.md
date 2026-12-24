# Eval report: workflow-path-audit

- Timestamp: 20261224T003408Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T003313Z-b6ed28; started 2026-12-24T00:34:08Z, ended 2026-12-24T00:36:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 2 call(s); agent $0.48, judge $0.00, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.2877 / 0.2877 |
| without_skill | 1 | 0 | 11/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.1897 / 0.1897 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2877 / 0.2877 | 0.1897 / 0.1897 | +0.0980 | +0.0980 |
| num_turns | 9 / 9 | 7 / 7 | +2 | +2 |
| duration_ms | 61597 / 61597 | 50519 / 50519 | +11078 | +11078 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 8125 / 8125 | 6723 / 6723 | +1402 | +1402 |
| cache_creation_input_tokens | 43676 / 43676 | 24634 / 24634 | +19042 | +19042 |
| cache_read_input_tokens | 317320 / 317320 | 239480 / 239480 | +77840 | +77840 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 1/1 | 1/1 |
| compiler-config-builds | 1/1 | 1/1 |
| node-version-file-builds | 1/1 | 1/1 |
| own-workflow-edit-builds | 1/1 | 1/1 |
| docs-only-reports-and-skips | 1/1 | 1/1 |
| source-change-builds | 1/1 | 1/1 |
| required-check-gates-inside | 1/1 | 0/1 |
| source-change-skips-docs | 1/1 | 1/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
