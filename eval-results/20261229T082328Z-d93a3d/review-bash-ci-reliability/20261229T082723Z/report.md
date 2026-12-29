# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T082723Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T082328Z-d93a3d; started 2026-12-29T08:27:23Z, ended 2026-12-29T08:29:23Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 4 call(s); agent $0.37, judge $0.09, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.2296 / 0.2296 |
| without_skill | 1 | 0 | 6/6 | 5.3 (5.3 to 5.3, 1 judged) | 0.1365 / 0.1365 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2296 / 0.2296 | 0.1365 / 0.1365 | +0.0931 | +0.0931 |
| num_turns | 9 / 9 | 4 / 4 | +5 | +5 |
| duration_ms | 56334 / 56334 | 42602 / 42602 | +13732 | +13732 |
| input_tokens | 16 / 16 | 8 / 8 | +8 | +8 |
| output_tokens | 6925 / 6925 | 5201 / 5201 | +1724 | +1724 |
| cache_creation_input_tokens | 33304 / 33304 | 17588 / 17588 | +15716 | +15716 |
| cache_read_input_tokens | 270635 / 270635 | 141124 / 141124 | +129511 | +129511 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
