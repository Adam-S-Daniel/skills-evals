# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T125226Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T123918Z-a23e77; started 2026-12-24T12:52:26Z, ended 2026-12-24T12:54:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 4 call(s); agent $0.37, judge $0.10, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.0 (4.0 to 4.0, 1 judged) | 0.1808 / 0.1808 |
| without_skill | 1 | 0 | 6/6 | 9.1 (9.1 to 9.1, 1 judged) | 0.1942 / 0.1942 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1808 / 0.1808 | 0.1942 / 0.1942 | -0.0134 | -0.0134 |
| num_turns | 6 / 6 | 7 / 7 | -1 | -1 |
| duration_ms | 32188 / 32188 | 59576 / 59576 | -27388 | -27388 |
| input_tokens | 10 / 10 | 14 / 14 | -4 | -4 |
| output_tokens | 4583 / 4583 | 7920 / 7920 | -3337 | -3337 |
| cache_creation_input_tokens | 30345 / 30345 | 21893 / 21893 | +8452 | +8452 |
| cache_read_input_tokens | 135463 / 135463 | 273707 / 273707 | -138244 | -138244 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
