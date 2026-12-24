# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T101151Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T100132Z-44f9ef; started 2026-12-24T10:11:51Z, ended 2026-12-24T10:14:27Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.02 over 4 call(s); agent $0.77, judge $0.25, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.77 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 6.0 (6.0 to 6.0, 1 judged) | 0.4311 / 0.4311 |
| without_skill | 1 | 0 | 6/6 | 7.8 (7.8 to 7.8, 1 judged) | 0.3343 / 0.3343 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4311 / 0.4311 | 0.3343 / 0.3343 | +0.0968 | +0.0968 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 58292 / 58292 | 67836 / 67836 | -9544 | -9544 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 5939 / 5939 | 6237 / 6237 | -298 | -298 |
| cache_creation_input_tokens | 33433 / 33433 | 20613 / 20613 | +12820 | +12820 |
| cache_read_input_tokens | 223962 / 223962 | 222864 / 222864 | +1098 | +1098 |
| tool_errors | 2 / 2 | 3 / 3 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
