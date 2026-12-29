# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T045239Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T045127Z-aa2258; started 2026-12-29T04:52:39Z, ended 2026-12-29T04:54:27Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.32, judge $0.09, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 6.9 (6.9 to 6.9, 1 judged) | 0.1860 / 0.1860 |
| without_skill | 1 | 0 | 6/6 | 8.3 (8.3 to 8.3, 1 judged) | 0.1339 / 0.1339 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1860 / 0.1860 | 0.1339 / 0.1339 | +0.0521 | +0.0521 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 43743 / 43743 | 41137 / 41137 | +2606 | +2606 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 5125 / 5125 | 4725 / 4725 | +400 | +400 |
| cache_creation_input_tokens | 30300 / 30300 | 17127 / 17127 | +13173 | +13173 |
| cache_read_input_tokens | 135357 / 135357 | 181430 / 181430 | -46073 | -46073 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
