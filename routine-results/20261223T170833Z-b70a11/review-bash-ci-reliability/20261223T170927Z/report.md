# Eval report: review-bash-ci-reliability

- Timestamp: 20261223T170927Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T170833Z-b70a11; started 2026-12-23T17:09:27Z, ended 2026-12-23T17:11:31Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.36, judge $0.10, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.3 (8.3 to 8.3, 1 judged) | 0.2260 / 0.2260 |
| without_skill | 1 | 0 | 6/7 | 9.3 (9.3 to 9.3, 1 judged) | 0.1291 / 0.1291 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2260 / 0.2260 | 0.1291 / 0.1291 | +0.0970 | +0.0970 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 69671 / 69671 | 31821 / 31821 | +37850 | +37850 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 5098 / 5098 | 4355 / 4355 | +743 | +743 |
| cache_creation_input_tokens | 34917 / 34917 | 16855 / 16855 | +18062 | +18062 |
| cache_read_input_tokens | 226594 / 226594 | 180812 / 180812 | +45782 | +45782 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
