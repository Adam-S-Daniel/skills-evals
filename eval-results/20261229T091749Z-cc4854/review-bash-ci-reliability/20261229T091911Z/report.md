# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T091911Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T091749Z-cc4854; started 2026-12-29T09:19:11Z, ended 2026-12-29T09:21:41Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.1 to 0.1, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.90 over 4 call(s); agent $0.65, judge $0.25, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.65 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 6.2 (6.2 to 6.2, 1 judged) | 0.3716 / 0.3716 |
| without_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.2779 / 0.2779 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3716 / 0.3716 | 0.2779 / 0.2779 | +0.0937 | +0.0937 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 44585 / 44585 | 69210 / 69210 | -24625 | -24625 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 5219 / 5219 | 5130 / 5130 | +89 | +89 |
| cache_creation_input_tokens | 31068 / 31068 | 17360 / 17360 | +13708 | +13708 |
| cache_read_input_tokens | 93441 / 93441 | 181994 / 181994 | -88553 | -88553 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
