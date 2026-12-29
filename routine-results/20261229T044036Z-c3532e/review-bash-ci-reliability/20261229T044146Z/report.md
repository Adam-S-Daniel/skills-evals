# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T044146Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T044036Z-c3532e; started 2026-12-29T04:41:46Z, ended 2026-12-29T04:43:20Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.31, judge $0.10, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.1 (8.1 to 8.1, 1 judged) | 0.1819 / 0.1819 |
| without_skill | 1 | 0 | 7/7 | 8.7 (8.7 to 8.7, 1 judged) | 0.1323 / 0.1323 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1819 / 0.1819 | 0.1323 / 0.1323 | +0.0496 | +0.0496 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 31281 / 31281 | 33943 / 33943 | -2662 | -2662 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4200 / 4200 | 4620 / 4620 | -420 | -420 |
| cache_creation_input_tokens | 30441 / 30441 | 16899 / 16899 | +13542 | +13542 |
| cache_read_input_tokens | 181429 / 181429 | 184828 / 184828 | -3399 | -3399 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
