# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T045647Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T045542Z-a0ef0c; started 2026-12-29T04:56:47Z, ended 2026-12-29T04:58:26Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.35, judge $0.10, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.1992 / 0.1992 |
| without_skill | 1 | 0 | 7/7 | 8.7 (8.7 to 8.7, 1 judged) | 0.1534 / 0.1534 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1992 / 0.1992 | 0.1534 / 0.1534 | +0.0457 | +0.0457 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 35567 / 35567 | 40343 / 40343 | -4776 | -4776 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 5336 / 5336 | 5824 / 5824 | -488 | -488 |
| cache_creation_input_tokens | 31899 / 31899 | 18105 / 18105 | +13794 | +13794 |
| cache_read_input_tokens | 181739 / 181739 | 227229 / 227229 | -45490 | -45490 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
