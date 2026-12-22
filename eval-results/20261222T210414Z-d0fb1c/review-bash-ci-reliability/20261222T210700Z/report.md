# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T210700Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T210414Z-d0fb1c; started 2026-12-22T21:07:00Z, ended 2026-12-22T21:08:34Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 6 call(s); agent $0.31, judge $0.12, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: test-runner-assertions (n=3)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 7/7 | 9.3 (9.2 to 9.5, 3 judged) | 0.1044 / 0.3132 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1044 / 0.1046 |
| num_turns | 5 / 5 |
| duration_ms | 20469.7 / 20344 |
| input_tokens | 10 / 10 |
| output_tokens | 2849.3 / 2901 |
| cache_creation_input_tokens | 14162.7 / 14183 |
| cache_read_input_tokens | 192396.7 / 192432 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflow-yaml-parses | 3/3 |
| workflow-file-present | 3/3 |
| grep-miss-recorded | 3/3 |
| cmp-difference-recorded | 3/3 |
| crash-recorded | 3/3 |
| green-run-and-mismatch-unchanged | 3/3 |
| code-and-fixtures-untouched | 3/3 |
