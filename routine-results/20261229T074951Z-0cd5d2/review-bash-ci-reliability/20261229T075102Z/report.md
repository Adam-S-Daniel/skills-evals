# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T075102Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T074951Z-0cd5d2; started 2026-12-29T07:51:02Z, ended 2026-12-29T07:52:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.82 over 4 call(s); agent $0.59, judge $0.23, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.59 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.3517 / 0.3517 |
| without_skill | 1 | 0 | 7/7 | 8.1 (8.1 to 8.1, 1 judged) | 0.2428 / 0.2428 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3517 / 0.3517 | 0.2428 / 0.2428 | +0.1089 | +0.1089 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 38719 / 38719 | 34545 / 34545 | +4174 | +4174 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4049 / 4049 | 3869 / 3869 | +180 | +180 |
| cache_creation_input_tokens | 30443 / 30443 | 17101 / 17101 | +13342 | +13342 |
| cache_read_input_tokens | 135869 / 135869 | 142901 / 142901 | -7032 | -7032 |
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
