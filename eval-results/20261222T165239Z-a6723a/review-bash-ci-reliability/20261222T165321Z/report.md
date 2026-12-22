# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T165321Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T165239Z-a6723a; started 2026-12-22T16:53:21Z, ended 2026-12-22T16:55:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.91 over 6 call(s); agent $0.67, judge $0.24, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.67 at the legacy rate

## Fixture: drift-report-capture (n=3)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5.7/7 | 8.6 (8.5 to 8.7, 3 judged) | 0.2219 / 0.6656 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2219 / 0.2340 |
| num_turns | 4.7 / 5 |
| duration_ms | 34184.3 / 33656 |
| input_tokens | 9.3 / 10 |
| output_tokens | 3201.7 / 3434 |
| cache_creation_input_tokens | 15324.3 / 15704 |
| cache_read_input_tokens | 175942 / 189771 |
| tool_errors | 1.3 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflow-yaml-parses | 3/3 |
| workflow-file-present | 3/3 |
| every-drifted-file-reported | 2/3 |
| unowned-template-not-fatal | 2/3 |
| clean-tree-still-passes | 2/3 |
| drift-and-missing-still-fail | 2/3 |
| config-data-untouched | 3/3 |
