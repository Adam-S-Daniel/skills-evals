# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T165541Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T165239Z-a6723a; started 2026-12-22T16:55:41Z, ended 2026-12-22T16:57:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 6 call(s); agent $0.36, judge $0.12, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: drift-report-capture (n=3)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 7/7 | 8.7 (8.4 to 9.0, 3 judged) | 0.1208 / 0.3624 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1208 / 0.1214 |
| num_turns | 6 / 6 |
| duration_ms | 24825.7 / 24494 |
| input_tokens | 12 / 12 |
| output_tokens | 3425 / 3359 |
| cache_creation_input_tokens | 15728.7 / 16027 |
| cache_read_input_tokens | 236127.7 / 236490 |
| tool_errors | 0.7 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflow-yaml-parses | 3/3 |
| workflow-file-present | 3/3 |
| every-drifted-file-reported | 3/3 |
| unowned-template-not-fatal | 3/3 |
| clean-tree-still-passes | 3/3 |
| drift-and-missing-still-fail | 3/3 |
| config-data-untouched | 3/3 |
