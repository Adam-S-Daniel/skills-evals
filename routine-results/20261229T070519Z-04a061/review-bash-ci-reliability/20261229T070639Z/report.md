# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T070639Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T070519Z-04a061; started 2026-12-29T07:06:39Z, ended 2026-12-29T07:08:23Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.85 over 4 call(s); agent $0.62, judge $0.23, guard $0.00; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.62 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.2 (8.2 to 8.2, 1 judged) | 0.3655 / 0.3655 |
| without_skill | 1 | 0 | 7/7 | 7.6 (7.6 to 7.6, 1 judged) | 0.2516 / 0.2516 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3655 / 0.3655 | 0.2516 / 0.2516 | +0.1139 | +0.1139 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 37269 / 37269 | 36601 / 36601 | +668 | +668 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4272 / 4272 | 4121 / 4121 | +151 | +151 |
| cache_creation_input_tokens | 31562 / 31562 | 17560 / 17560 | +14002 | +14002 |
| cache_read_input_tokens | 137458 / 137458 | 143214 / 143214 | -5756 | -5756 |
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
