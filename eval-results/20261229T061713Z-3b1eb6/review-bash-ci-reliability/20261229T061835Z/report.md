# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T061835Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T061713Z-3b1eb6; started 2026-12-29T06:18:35Z, ended 2026-12-29T06:20:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 4 call(s); agent $0.33, judge $0.09, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.42 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.1925 / 0.1925 |
| without_skill | 1 | 0 | 6/6 | 8.3 (8.3 to 8.3, 1 judged) | 0.1401 / 0.1401 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1925 / 0.1925 | 0.1401 / 0.1401 | +0.0524 | +0.0524 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 41553 / 41553 | 38211 / 38211 | +3342 | +3342 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 5150 / 5150 | 5011 / 5011 | +139 | +139 |
| cache_creation_input_tokens | 30739 / 30739 | 17938 / 17938 | +12801 | +12801 |
| cache_read_input_tokens | 180107 / 180107 | 182531 / 182531 | -2424 | -2424 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
