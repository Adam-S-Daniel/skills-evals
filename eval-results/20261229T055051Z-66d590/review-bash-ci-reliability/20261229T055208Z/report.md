# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T055208Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T055051Z-66d590; started 2026-12-29T05:52:08Z, ended 2026-12-29T05:53:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 4 call(s); agent $0.36, judge $0.10, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.2050 / 0.2050 |
| without_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.1559 / 0.1559 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2050 / 0.2050 | 0.1559 / 0.1559 | +0.0491 | +0.0491 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 37375 / 37375 | 38168 / 38168 | -793 | -793 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 5081 / 5081 | 5443 / 5443 | -362 | -362 |
| cache_creation_input_tokens | 32847 / 32847 | 18571 / 18571 | +14276 | +14276 |
| cache_read_input_tokens | 227845 / 227845 | 271580 / 271580 | -43735 | -43735 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
