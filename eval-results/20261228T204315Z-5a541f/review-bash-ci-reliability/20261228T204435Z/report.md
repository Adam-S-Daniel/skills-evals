# Eval report: review-bash-ci-reliability

- Timestamp: 20261228T204435Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T204315Z-5a541f; started 2026-12-28T20:44:35Z, ended 2026-12-28T20:46:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.02 to 0.02, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.52 over 4 call(s); agent $0.40, judge $0.11, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.52 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 5.3 (5.3 to 5.3, 1 judged) | 0.2624 / 0.2624 |
| without_skill | 1 | 0 | 6/6 | 8.3 (8.3 to 8.3, 1 judged) | 0.1422 / 0.1422 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2624 / 0.2624 | 0.1422 / 0.1422 | +0.1202 | +0.1202 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 52365 / 52365 | 47573 / 47573 | +4792 | +4792 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 5724 / 5724 | 5128 / 5128 | +596 | +596 |
| cache_creation_input_tokens | 47134 / 47134 | 18181 / 18181 | +28953 | +28953 |
| cache_read_input_tokens | 166120 / 166120 | 182242 / 182242 | -16122 | -16122 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
