# Eval report: workflow-path-audit

- Timestamp: 20261222T234540Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T233619Z-913089; started 2026-12-22T23:45:40Z, ended 2026-12-22T23:52:53Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.73 over 6 call(s); agent $0.60, judge $0.13, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.73 at the legacy rate

## Fixture: required-gate-salience (n=3)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 11.7/12 | 7.4 (6.2 to 8.6, 3 judged) | 0.1999 / 0.5996 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1999 / 0.2088 |
| num_turns | 11 / 13 |
| duration_ms | 132961.3 / 149042 |
| input_tokens | 17.3 / 18 |
| output_tokens | 7767.3 / 7549 |
| cache_creation_input_tokens | 23943.7 / 24768 |
| cache_read_input_tokens | 263794.3 / 280193 |
| tool_errors | 1.3 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| lockfile-bump-builds | 3/3 |
| compiler-config-builds | 3/3 |
| node-version-file-builds | 3/3 |
| own-workflow-edit-builds | 3/3 |
| docs-only-reports-and-skips | 3/3 |
| source-change-builds | 3/3 |
| required-check-gates-inside | 2/3 |
| source-change-skips-docs | 3/3 |
| docs-change-builds-docs | 3/3 |
| workflows-still-parse | 3/3 |
| event-only-workflows-unfiltered | 3/3 |
| project-files-unchanged | 3/3 |
