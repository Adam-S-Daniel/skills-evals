# Eval report: workflow-path-audit

- Timestamp: 20261213T163041Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T162920Z-b5e271; started 2026-12-13T16:30:41Z, ended 2026-12-13T16:35:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.42 to 0.42, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $2.10 over 4 call(s); agent $1.82, judge $0.28, guard $0.00; last agent call $1.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.12 points of the weekly meter (0.09 to 0.16); Fable meter 0.04 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5, claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/12 | 4.2 (4.2 to 4.2, 1 judged) | 0.7227 / 0.7227 |
| without_skill | 1 | 0 | 11/12 | 6.4 (6.4 to 6.4, 1 judged) | 1.0923 / 1.0923 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.7227 / 0.7227 | 1.0923 / 1.0923 | -0.3696 | -0.3696 |
| num_turns | 14 / 14 | 12 / 12 | +2 | +2 |
| duration_ms | 81929 / 81929 | 198516 / 198516 | -116587 | -116587 |
| input_tokens | 28 / 28 | 24 / 24 | +4 | +4 |
| output_tokens | 8483 / 8483 | 15523 / 15523 | -7040 | -7040 |
| cache_creation_input_tokens | 52798 / 52798 | 55009 / 55009 | -2211 | -2211 |
| cache_read_input_tokens | 652724 / 652724 | 592232 / 592232 | +60492 | +60492 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 0/1 | 1/1 |
| compiler-config-builds | 0/1 | 1/1 |
| node-version-file-builds | 0/1 | 1/1 |
| own-workflow-edit-builds | 0/1 | 1/1 |
| docs-only-reports-and-skips | 1/1 | 1/1 |
| source-change-builds | 1/1 | 1/1 |
| required-check-gates-inside | 1/1 | 1/1 |
| source-change-skips-docs | 0/1 | 1/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 0/1 |
