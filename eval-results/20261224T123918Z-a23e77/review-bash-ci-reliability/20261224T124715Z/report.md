# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T124715Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T123918Z-a23e77; started 2026-12-24T12:47:15Z, ended 2026-12-24T12:48:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.33, judge $0.11, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 7.5 (7.5 to 7.5, 1 judged) | 0.1918 / 0.1918 |
| without_skill | 1 | 0 | 6/6 | 8.4 (8.4 to 8.4, 1 judged) | 0.1400 / 0.1400 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1918 / 0.1918 | 0.1400 / 0.1400 | +0.0518 | +0.0518 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 34841 / 34841 | 39377 / 39377 | -4536 | -4536 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4931 / 4931 | 5281 / 5281 | -350 | -350 |
| cache_creation_input_tokens | 31139 / 31139 | 17235 / 17235 | +13904 | +13904 |
| cache_read_input_tokens | 179274 / 179274 | 182064 / 182064 | -2790 | -2790 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
