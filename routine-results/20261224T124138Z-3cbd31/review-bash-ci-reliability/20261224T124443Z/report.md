# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T124443Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124138Z-3cbd31; started 2026-12-24T12:44:43Z, ended 2026-12-24T12:46:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 4 call(s); agent $0.36, judge $0.10, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.9 (8.9 to 8.9, 1 judged) | 0.2066 / 0.2066 |
| without_skill | 1 | 0 | 7/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.1516 / 0.1516 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2066 / 0.2066 | 0.1516 / 0.1516 | +0.0550 | +0.0550 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 40356 / 40356 | 37462 / 37462 | +2894 | +2894 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 5617 / 5617 | 5311 / 5311 | +306 | +306 |
| cache_creation_input_tokens | 31899 / 31899 | 18863 / 18863 | +13036 | +13036 |
| cache_read_input_tokens | 228282 / 228282 | 230152 / 230152 | -1870 | -1870 |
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
