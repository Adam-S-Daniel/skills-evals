# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T084011Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T083631Z-7e60ad; started 2026-12-29T08:40:11Z, ended 2026-12-29T08:42:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.34, judge $0.10, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 5.5 (5.5 to 5.5, 1 judged) | 0.1865 / 0.1865 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.1532 / 0.1532 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1865 / 0.1865 | 0.1532 / 0.1532 | +0.0333 | +0.0333 |
| num_turns | 6 / 6 | 7 / 7 | -1 | -1 |
| duration_ms | 37435 / 37435 | 67338 / 67338 | -29903 | -29903 |
| input_tokens | 10 / 10 | 14 / 14 | -4 | -4 |
| output_tokens | 5081 / 5081 | 5697 / 5697 | -616 | -616 |
| cache_creation_input_tokens | 30511 / 30511 | 17422 / 17422 | +13089 | +13089 |
| cache_read_input_tokens | 135883 / 135883 | 265125 / 265125 | -129242 | -129242 |
| tool_errors | 0 / 0 | 4 / 4 | -4 | -4 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
