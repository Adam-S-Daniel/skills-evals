# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T082855Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T082108Z-822f25; started 2026-12-24T08:28:55Z, ended 2026-12-24T08:30:58Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 4 call(s); agent $0.38, judge $0.10, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.1939 / 0.1939 |
| without_skill | 1 | 0 | 6/6 | 9.1 (9.1 to 9.1, 1 judged) | 0.1833 / 0.1833 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1939 / 0.1939 | 0.1833 / 0.1833 | +0.0106 | +0.0106 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 35545 / 35545 | 61384 / 61384 | -25839 | -25839 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 5134 / 5134 | 7343 / 7343 | -2209 | -2209 |
| cache_creation_input_tokens | 31088 / 31088 | 20748 / 20748 | +10340 | +10340 |
| cache_read_input_tokens | 182065 / 182065 | 268401 / 268401 | -86336 | -86336 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
