# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T042205Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T042047Z-de084c; started 2026-12-29T04:22:05Z, ended 2026-12-29T04:23:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.06 to 0.06, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 4 call(s); agent $0.32, judge $0.10, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.42 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.1872 / 0.1872 |
| without_skill | 1 | 0 | 6/6 | 7.2 (7.2 to 7.2, 1 judged) | 0.1315 / 0.1315 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1872 / 0.1872 | 0.1315 / 0.1315 | +0.0558 | +0.0558 |
| num_turns | 9 / 9 | 5 / 5 | +4 | +4 |
| duration_ms | 35346 / 35346 | 32906 / 32906 | +2440 | +2440 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4790 / 4790 | 4682 / 4682 | +108 | +108 |
| cache_creation_input_tokens | 30359 / 30359 | 16604 / 16604 | +13755 | +13755 |
| cache_read_input_tokens | 178823 / 178823 | 182045 / 182045 | -3222 | -3222 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
