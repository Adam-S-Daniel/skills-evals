# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T091250Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T090404Z-2c5d62; started 2026-12-24T09:12:50Z, ended 2026-12-24T09:14:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 4 call(s); agent $0.36, judge $0.11, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.2080 / 0.2080 |
| without_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.1494 / 0.1494 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2080 / 0.2080 | 0.1494 / 0.1494 | +0.0586 | +0.0586 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 43566 / 43566 | 40713 / 40713 | +2853 | +2853 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 6071 / 6071 | 5560 / 5560 | +511 | +511 |
| cache_creation_input_tokens | 32260 / 32260 | 17800 / 17800 | +14460 | +14460 |
| cache_read_input_tokens | 181766 / 181766 | 225394 / 225394 | -43628 | -43628 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
