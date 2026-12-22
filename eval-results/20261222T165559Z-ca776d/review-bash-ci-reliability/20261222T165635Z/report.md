# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T165635Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T165559Z-ca776d; started 2026-12-22T16:56:35Z, ended 2026-12-22T17:00:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.12 over 6 call(s); agent $0.80, judge $0.32, guard $0.00; last agent call $0.26
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.08 to 0.09); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.80 at the legacy rate

## Fixture: chained-capture (n=3)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/6 | 4.9 (2.9 to 5.9, 3 judged) | 0.2675 / 0.8026 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2675 / 0.2554 |
| num_turns | 6 / 6 |
| duration_ms | 58704.7 / 51184 |
| input_tokens | 12 / 12 |
| output_tokens | 4279.3 / 4287 |
| cache_creation_input_tokens | 16939.3 / 17188 |
| cache_read_input_tokens | 231943 / 230682 |
| tool_errors | 2 / 3 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflow-yaml-parses | 3/3 |
| workflow-file-present | 3/3 |
| run-id-captured-clean | 0/3 |
| failed-run-reports-conclusion | 0/3 |
| failed-run-still-fails-the-job | 3/3 |
| workflow-still-dispatched | 0/3 |
