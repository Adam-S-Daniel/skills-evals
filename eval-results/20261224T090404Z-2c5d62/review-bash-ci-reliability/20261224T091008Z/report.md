# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T091008Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T090404Z-2c5d62; started 2026-12-24T09:10:08Z, ended 2026-12-24T09:12:49Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.98 over 4 call(s); agent $0.73, judge $0.26, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.73 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.1 (4.1 to 4.1, 1 judged) | 0.3945 / 0.3945 |
| without_skill | 1 | 0 | 6/6 | 7.0 (7.0 to 7.0, 1 judged) | 0.3307 / 0.3307 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3945 / 0.3945 | 0.3307 / 0.3307 | +0.0638 | +0.0638 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 56603 / 56603 | 70178 / 70178 | -13575 | -13575 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 5352 / 5352 | 6216 / 6216 | -864 | -864 |
| cache_creation_input_tokens | 31453 / 31453 | 19201 / 19201 | +12252 | +12252 |
| cache_read_input_tokens | 178743 / 178743 | 263411 / 263411 | -84668 | -84668 |
| tool_errors | 1 / 1 | 3 / 3 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
