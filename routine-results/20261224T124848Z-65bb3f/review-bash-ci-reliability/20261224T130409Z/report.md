# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T130409Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124848Z-65bb3f; started 2026-12-24T13:04:09Z, ended 2026-12-24T13:06:10Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.59 to 0.59, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.62 over 4 call(s); agent $0.52, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.62 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 7.8 (7.8 to 7.8, 1 judged) | 0.3883 / 0.3883 |
| without_skill | 1 | 0 | 6/7 | 9.3 (9.3 to 9.3, 1 judged) | 0.1354 / 0.1354 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3883 / 0.3883 | 0.1354 / 0.1354 | +0.2529 | +0.2529 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 62728 / 62728 | 34550 / 34550 | +28178 | +28178 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 4771 / 4771 | 4759 / 4759 | +12 | +12 |
| cache_creation_input_tokens | 34819 / 34819 | 17419 / 17419 | +17400 | +17400 |
| cache_read_input_tokens | 225988 / 225988 | 181014 / 181014 | +44974 | +44974 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
