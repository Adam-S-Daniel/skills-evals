# Eval report: workflow-path-audit

- Timestamp: 20261213T195049Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T194622Z-5af39b; started 2026-12-13T19:50:49Z, ended 2026-12-13T19:51:43Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 4 call(s); agent $0.32, judge $0.07, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.04); Fable meter 0.00 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 9.4 (9.4 to 9.4, 1 judged) | 0.1606 / 0.1606 |
| without_skill | 1 | 0 | 12/12 | 8.6 (8.6 to 8.6, 1 judged) | 0.1606 / 0.1606 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1606 / 0.1606 | 0.1606 / 0.1606 | 0 | 0 |
| num_turns | 5 / 5 | 6 / 6 | -1 | -1 |
| duration_ms | 16680 / 16680 | 15347 / 15347 | +1333 | +1333 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1466 / 1466 | 1527 / 1527 | -61 | -61 |
| cache_creation_input_tokens | 31636 / 31636 | 31497 / 31497 | +139 | +139 |
| cache_read_input_tokens | 193618 / 193618 | 192886 / 192886 | +732 | +732 |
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
| project-files-unchanged | 1/1 | 1/1 |
