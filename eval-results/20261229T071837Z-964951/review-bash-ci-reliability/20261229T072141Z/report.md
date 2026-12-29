# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T072141Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T071837Z-964951; started 2026-12-29T07:21:41Z, ended 2026-12-29T07:23:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.34, judge $0.09, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.6 (7.6 to 7.6, 1 judged) | 0.2045 / 0.2045 |
| without_skill | 1 | 0 | 7/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.1308 / 0.1308 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2045 / 0.2045 | 0.1308 / 0.1308 | +0.0736 | +0.0736 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 34549 / 34549 | 33303 / 33303 | +1246 | +1246 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 5234 / 5234 | 4501 / 4501 | +733 | +733 |
| cache_creation_input_tokens | 32326 / 32326 | 16791 / 16791 | +15535 | +15535 |
| cache_read_input_tokens | 228037 / 228037 | 186498 / 186498 | +41539 | +41539 |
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
