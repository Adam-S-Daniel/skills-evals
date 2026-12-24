# Eval report: workflow-path-audit

- Timestamp: 20261224T042216Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T041044Z-efc41b; started 2026-12-24T04:22:16Z, ended 2026-12-24T04:25:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.24 over 4 call(s); agent $1.00, judge $0.24, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.09 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.00 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.2 (8.2 to 8.2, 1 judged) | 0.5907 / 0.5907 |
| without_skill | 1 | 0 | 12/12 | 7.4 (7.4 to 7.4, 1 judged) | 0.4047 / 0.4047 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5907 / 0.5907 | 0.4047 / 0.4047 | +0.1859 | +0.1859 |
| num_turns | 9 / 9 | 7 / 7 | +2 | +2 |
| duration_ms | 71364 / 71364 | 67555 / 67555 | +3809 | +3809 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 8452 / 8452 | 7471 / 7471 | +981 | +981 |
| cache_creation_input_tokens | 44714 / 44714 | 26835 / 26835 | +17879 | +17879 |
| cache_read_input_tokens | 319208 / 319208 | 203008 / 203008 | +116200 | +116200 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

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
