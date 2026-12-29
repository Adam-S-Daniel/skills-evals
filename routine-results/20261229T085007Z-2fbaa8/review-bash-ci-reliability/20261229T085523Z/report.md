# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T085523Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T085007Z-2fbaa8; started 2026-12-29T08:55:23Z, ended 2026-12-29T08:57:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 4 call(s); agent $0.38, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.5 (8.5 to 8.5, 1 judged) | 0.2391 / 0.2391 |
| without_skill | 1 | 0 | 6/6 | 8.3 (8.3 to 8.3, 1 judged) | 0.1406 / 0.1406 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2391 / 0.2391 | 0.1406 / 0.1406 | +0.0985 | +0.0985 |
| num_turns | 9 / 9 | 6 / 6 | +3 | +3 |
| duration_ms | 70080 / 70080 | 50126 / 50126 | +19954 | +19954 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 7030 / 7030 | 4805 / 4805 | +2225 | +2225 |
| cache_creation_input_tokens | 35360 / 35360 | 17522 / 17522 | +17838 | +17838 |
| cache_read_input_tokens | 273627 / 273627 | 224599 / 224599 | +49028 | +49028 |
| tool_errors | 0 / 0 | 3 / 3 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
