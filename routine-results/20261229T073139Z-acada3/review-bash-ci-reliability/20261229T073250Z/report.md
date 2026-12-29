# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T073250Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T073139Z-acada3; started 2026-12-29T07:32:50Z, ended 2026-12-29T07:36:34Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.12 over 4 call(s); agent $0.87, judge $0.25, guard $0.00; last agent call $0.45
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.08 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.87 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.4273 / 0.4273 |
| without_skill | 1 | 0 | 6/6 | 7.5 (7.5 to 7.5, 1 judged) | 0.4468 / 0.4468 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4273 / 0.4273 | 0.4468 / 0.4468 | -0.0195 | -0.0195 |
| num_turns | 9 / 9 | 10 / 10 | -1 | -1 |
| duration_ms | 74429 / 74429 | 118040 / 118040 | -43611 | -43611 |
| input_tokens | 14 / 14 | 18 / 18 | -4 | -4 |
| output_tokens | 5850 / 5850 | 9064 / 9064 | -3214 | -3214 |
| cache_creation_input_tokens | 33168 / 33168 | 23972 / 23972 | +9196 | +9196 |
| cache_read_input_tokens | 224307 / 224307 | 368391 / 368391 | -144084 | -144084 |
| tool_errors | 3 / 3 | 4 / 4 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
