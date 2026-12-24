# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T101009Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T100132Z-44f9ef; started 2026-12-24T10:10:09Z, ended 2026-12-24T10:11:50Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.35, judge $0.10, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.2010 / 0.2010 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.1456 / 0.1456 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2010 / 0.2010 | 0.1456 / 0.1456 | +0.0554 | +0.0554 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 38694 / 38694 | 39973 / 39973 | -1279 | -1279 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 5449 / 5449 | 5319 / 5319 | +130 | +130 |
| cache_creation_input_tokens | 32136 / 32136 | 17520 / 17520 | +14616 | +14616 |
| cache_read_input_tokens | 179885 / 179885 | 223179 / 223179 | -43294 | -43294 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
