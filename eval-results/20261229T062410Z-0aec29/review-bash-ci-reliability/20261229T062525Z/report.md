# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T062525Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T062410Z-0aec29; started 2026-12-29T06:25:25Z, ended 2026-12-29T06:28:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.84 over 4 call(s); agent $0.74, judge $0.10, guard $0.00; last agent call $0.38
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.82 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.3 (8.3 to 8.3, 1 judged) | 0.3572 / 0.3572 |
| without_skill | 1 | 0 | 6/7 | 9.1 (9.1 to 9.1, 1 judged) | 0.3834 / 0.3834 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3572 / 0.3572 | 0.3834 / 0.3834 | -0.0262 | -0.0262 |
| num_turns | 7 / 7 | 20 / 20 | -13 | -13 |
| duration_ms | 58034 / 58034 | 115040 / 115040 | -57006 | -57006 |
| input_tokens | 14 / 14 | 40 / 40 | -26 | -26 |
| output_tokens | 3943 / 3943 | 9759 / 9759 | -5816 | -5816 |
| cache_creation_input_tokens | 32869 / 32869 | 47101 / 47101 | -14232 | -14232 |
| cache_read_input_tokens | 180317 / 180317 | 783650 / 783650 | -603333 | -603333 |
| tool_errors | 1 / 1 | 4 / 4 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
