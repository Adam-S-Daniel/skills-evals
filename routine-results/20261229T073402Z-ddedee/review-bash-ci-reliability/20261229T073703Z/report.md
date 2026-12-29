# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T073703Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T073402Z-ddedee; started 2026-12-29T07:37:03Z, ended 2026-12-29T07:38:35Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.32, judge $0.09, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.2 (8.2 to 8.2, 1 judged) | 0.1824 / 0.1824 |
| without_skill | 1 | 0 | 7/7 | 8.7 (8.7 to 8.7, 1 judged) | 0.1364 / 0.1364 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1824 / 0.1824 | 0.1364 / 0.1364 | +0.0460 | +0.0460 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 30937 / 30937 | 38940 / 38940 | -8003 | -8003 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4331 / 4331 | 4941 / 4941 | -610 | -610 |
| cache_creation_input_tokens | 30272 / 30272 | 17142 / 17142 | +13130 | +13130 |
| cache_read_input_tokens | 179916 / 179916 | 184116 / 184116 | -4200 | -4200 |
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
