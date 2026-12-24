# Eval report: workflow-path-audit

- Timestamp: 20261224T022819Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T022210Z-e673e4; started 2026-12-24T02:28:19Z, ended 2026-12-24T02:31:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.35 to 0.35, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.93 over 2 call(s); agent $0.93, judge $0.00, guard $0.00; last agent call $0.48
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.93 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.4517 / 0.4517 |
| without_skill | 1 | 0 | 11/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.4760 / 0.4760 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4517 / 0.4517 | 0.4760 / 0.4760 | -0.0244 | -0.0244 |
| num_turns | 6 / 6 | 7 / 7 | -1 | -1 |
| duration_ms | 41650 / 41650 | 102910 / 102910 | -61260 | -61260 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 4678 / 4678 | 9504 / 9504 | -4826 | -4826 |
| cache_creation_input_tokens | 41023 / 41023 | 29405 / 29405 | +11618 | +11618 |
| cache_read_input_tokens | 149332 / 149332 | 253214 / 253214 | -103882 | -103882 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 1/1 | 1/1 |
| compiler-config-builds | 1/1 | 1/1 |
| node-version-file-builds | 1/1 | 1/1 |
| own-workflow-edit-builds | 1/1 | 1/1 |
| docs-only-reports-and-skips | 1/1 | 1/1 |
| source-change-builds | 1/1 | 1/1 |
| required-check-gates-inside | 1/1 | 1/1 |
| source-change-skips-docs | 1/1 | 1/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 0/1 |
