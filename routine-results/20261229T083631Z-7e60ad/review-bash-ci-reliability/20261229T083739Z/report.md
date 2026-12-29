# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T083739Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T083631Z-7e60ad; started 2026-12-29T08:37:39Z, ended 2026-12-29T08:40:10Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.94 over 4 call(s); agent $0.69, judge $0.25, guard $0.00; last agent call $0.26
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.69 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.6 (4.6 to 4.6, 1 judged) | 0.4373 / 0.4373 |
| without_skill | 1 | 0 | 6/6 | 7.0 (7.0 to 7.0, 1 judged) | 0.2564 / 0.2564 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4373 / 0.4373 | 0.2564 / 0.2564 | +0.1810 | +0.1810 |
| num_turns | 8 / 8 | 3 / 3 | +5 | +5 |
| duration_ms | 75428 / 75428 | 41942 / 41942 | +33486 | +33486 |
| input_tokens | 14 / 14 | 6 / 6 | +8 | +8 |
| output_tokens | 6360 / 6360 | 4869 / 4869 | +1491 | +1491 |
| cache_creation_input_tokens | 33103 / 33103 | 17326 / 17326 | +15777 | +15777 |
| cache_read_input_tokens | 226303 / 226303 | 101777 / 101777 | +124526 | +124526 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
