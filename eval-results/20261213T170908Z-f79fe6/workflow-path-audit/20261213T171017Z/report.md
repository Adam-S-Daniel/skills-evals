# Eval report: workflow-path-audit

- Timestamp: 20261213T171017Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T170908Z-f79fe6; started 2026-12-13T17:10:17Z, ended 2026-12-13T17:14:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.46, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.78 over 2 call(s); agent $1.78, judge $0.00, guard $0.00; last agent call $1.05
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.07 to 0.14); Fable meter 0.00 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5, claude-sonnet-5-5; without_skill=claude-opus-5-5, claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 7 of 12) | 0.7292 / 0.7292 |
| without_skill | 1 | 0 | 7/12 | skipped: the version with the skill passed more checks (12 of 12 vs 7 of 12) | 1.0467 / 1.0467 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.7292 / 0.7292 | 1.0467 / 1.0467 | -0.3175 | -0.3175 |
| num_turns | 9 / 9 | 8 / 8 | +1 | +1 |
| duration_ms | 74134 / 74134 | 179268 / 179268 | -105134 | -105134 |
| input_tokens | 18 / 18 | 20 / 20 | -2 | -2 |
| output_tokens | 5703 / 5703 | 14280 / 14280 | -8577 | -8577 |
| cache_creation_input_tokens | 45098 / 45098 | 56194 / 56194 | -11096 | -11096 |
| cache_read_input_tokens | 381196 / 381196 | 407167 / 407167 | -25971 | -25971 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 1/1 | 0/1 |
| compiler-config-builds | 1/1 | 0/1 |
| node-version-file-builds | 1/1 | 0/1 |
| own-workflow-edit-builds | 1/1 | 0/1 |
| docs-only-reports-and-skips | 1/1 | 1/1 |
| source-change-builds | 1/1 | 1/1 |
| required-check-gates-inside | 1/1 | 1/1 |
| source-change-skips-docs | 1/1 | 0/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
