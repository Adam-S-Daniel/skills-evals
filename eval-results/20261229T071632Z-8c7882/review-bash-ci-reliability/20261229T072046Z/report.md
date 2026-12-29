# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T072046Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T071632Z-8c7882; started 2026-12-29T07:20:46Z, ended 2026-12-29T07:22:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.33, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 5.0 (5.0 to 5.0, 1 judged) | 0.1891 / 0.1891 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.1382 / 0.1382 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1891 / 0.1891 | 0.1382 / 0.1382 | +0.0509 | +0.0509 |
| num_turns | 9 / 9 | 5 / 5 | +4 | +4 |
| duration_ms | 33340 / 33340 | 38453 / 38453 | -5113 | -5113 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4630 / 4630 | 5089 / 5089 | -459 | -459 |
| cache_creation_input_tokens | 31218 / 31218 | 17262 / 17262 | +13956 | +13956 |
| cache_read_input_tokens | 179311 / 179311 | 182219 / 182219 | -2908 | -2908 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
