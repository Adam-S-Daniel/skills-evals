# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T113620Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T113021Z-9bb27b; started 2026-12-24T11:36:20Z, ended 2026-12-24T11:37:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.55, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.35, judge $0.09, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.6 (8.6 to 8.6, 1 judged) | 0.1977 / 0.1977 |
| without_skill | 1 | 0 | 7/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.1531 / 0.1531 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1977 / 0.1977 | 0.1531 / 0.1531 | +0.0447 | +0.0447 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 35249 / 35249 | 39370 / 39370 | -4121 | -4121 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 5051 / 5051 | 5471 / 5471 | -420 | -420 |
| cache_creation_input_tokens | 32214 / 32214 | 18857 / 18857 | +13357 | +13357 |
| cache_read_input_tokens | 183541 / 183541 | 229088 / 229088 | -45547 | -45547 |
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
