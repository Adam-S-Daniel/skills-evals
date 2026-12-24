# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T102339Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T101401Z-cb4b02; started 2026-12-24T10:23:39Z, ended 2026-12-24T10:25:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.34, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.9 (8.9 to 8.9, 1 judged) | 0.1989 / 0.1989 |
| without_skill | 1 | 0 | 7/7 | 8.5 (8.5 to 8.5, 1 judged) | 0.1394 / 0.1394 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1989 / 0.1989 | 0.1394 / 0.1394 | +0.0595 | +0.0595 |
| num_turns | 9 / 9 | 5 / 5 | +4 | +4 |
| duration_ms | 36269 / 36269 | 35372 / 35372 | +897 | +897 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 5171 / 5171 | 5046 / 5046 | +125 | +125 |
| cache_creation_input_tokens | 31113 / 31113 | 17576 / 17576 | +13537 | +13537 |
| cache_read_input_tokens | 227051 / 227051 | 185963 / 185963 | +41088 | +41088 |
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
