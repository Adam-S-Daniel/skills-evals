# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T170018Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T165559Z-ca776d; started 2026-12-22T17:00:18Z, ended 2026-12-22T17:04:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.58 over 6 call(s); agent $0.45, judge $0.14, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.58 at the legacy rate

## Fixture: chained-capture (n=3)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.7/6 | 7.0 (5.9 to 7.8, 3 judged) | 0.1494 / 0.4482 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1494 / 0.1409 |
| num_turns | 7.7 / 8 |
| duration_ms | 72935.3 / 73310 |
| input_tokens | 14 / 14 |
| output_tokens | 5284.7 / 4822 |
| cache_creation_input_tokens | 17154.3 / 16272 |
| cache_read_input_tokens | 279216.7 / 275355 |
| tool_errors | 1 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflow-yaml-parses | 3/3 |
| workflow-file-present | 3/3 |
| run-id-captured-clean | 0/3 |
| failed-run-reports-conclusion | 0/3 |
| failed-run-still-fails-the-job | 3/3 |
| workflow-still-dispatched | 2/3 |
