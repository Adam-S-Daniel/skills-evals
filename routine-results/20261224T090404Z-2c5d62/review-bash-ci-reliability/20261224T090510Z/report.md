# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T090510Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T090404Z-2c5d62; started 2026-12-24T09:05:10Z, ended 2026-12-24T09:08:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.25 over 4 call(s); agent $1.01, judge $0.24, guard $0.00; last agent call $0.64
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.01 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 5.7 (5.7 to 5.7, 1 judged) | 0.3732 / 0.3732 |
| without_skill | 1 | 0 | 6/6 | 7.5 (7.5 to 7.5, 1 judged) | 0.6379 / 0.6379 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3732 / 0.3732 | 0.6379 / 0.6379 | -0.2647 | -0.2647 |
| num_turns | 6 / 6 | 16 / 16 | -10 | -10 |
| duration_ms | 49108 / 49108 | 98565 / 98565 | -49457 | -49457 |
| input_tokens | 10 / 10 | 26 / 26 | -16 | -16 |
| output_tokens | 5066 / 5066 | 11157 / 11157 | -6091 | -6091 |
| cache_creation_input_tokens | 30590 / 30590 | 38786 / 38786 | -8196 | -8196 |
| cache_read_input_tokens | 135663 / 135663 | 522085 / 522085 | -386422 | -386422 |
| tool_errors | 1 / 1 | 5 / 5 | -4 | -4 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
