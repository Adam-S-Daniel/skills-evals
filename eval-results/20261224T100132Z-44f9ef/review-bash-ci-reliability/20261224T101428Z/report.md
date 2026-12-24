# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T101428Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T100132Z-44f9ef; started 2026-12-24T10:14:28Z, ended 2026-12-24T10:16:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.34, judge $0.11, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 6.7 (6.7 to 6.7, 1 judged) | 0.1862 / 0.1862 |
| without_skill | 1 | 0 | 6/6 | 7.7 (7.7 to 7.7, 1 judged) | 0.1490 / 0.1490 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1862 / 0.1862 | 0.1490 / 0.1490 | +0.0372 | +0.0372 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 34035 / 34035 | 39497 / 39497 | -5462 | -5462 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 5069 / 5069 | 5368 / 5368 | -299 | -299 |
| cache_creation_input_tokens | 30506 / 30506 | 18193 / 18193 | +12313 | +12313 |
| cache_read_input_tokens | 135121 / 135121 | 225388 / 225388 | -90267 | -90267 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
