# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T084034Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T083912Z-77db14; started 2026-12-29T08:40:34Z, ended 2026-12-29T08:42:41Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.90 over 4 call(s); agent $0.66, judge $0.24, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.66 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.6 (7.6 to 7.6, 1 judged) | 0.3668 / 0.3668 |
| without_skill | 1 | 0 | 7/7 | 7.5 (7.5 to 7.5, 1 judged) | 0.2947 / 0.2947 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3668 / 0.3668 | 0.2947 / 0.2947 | +0.0720 | +0.0720 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 40655 / 40655 | 51858 / 51858 | -11203 | -11203 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 4254 / 4254 | 5455 / 5455 | -1201 | -1201 |
| cache_creation_input_tokens | 31814 / 31814 | 18550 / 18550 | +13264 | +13264 |
| cache_read_input_tokens | 135646 / 135646 | 186022 / 186022 | -50376 | -50376 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
