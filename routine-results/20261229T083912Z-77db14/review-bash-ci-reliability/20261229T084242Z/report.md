# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T084242Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T083912Z-77db14; started 2026-12-29T08:42:42Z, ended 2026-12-29T08:44:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.32, judge $0.09, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.1855 / 0.1855 |
| without_skill | 1 | 0 | 7/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.1303 / 0.1303 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1855 / 0.1855 | 0.1303 / 0.1303 | +0.0553 | +0.0553 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 33880 / 33880 | 31750 / 31750 | +2130 | +2130 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4357 / 4357 | 4287 / 4287 | +70 | +70 |
| cache_creation_input_tokens | 30940 / 30940 | 17192 / 17192 | +13748 | +13748 |
| cache_read_input_tokens | 181870 / 181870 | 186181 / 186181 | -4311 | -4311 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
