# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T210456Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T210414Z-d0fb1c; started 2026-12-22T21:04:56Z, ended 2026-12-22T21:06:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.87 over 6 call(s); agent $0.59, judge $0.28, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.07); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.59 at the legacy rate

## Fixture: test-runner-assertions (n=3)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 7/7 | 9.0 (9.0 to 9.0, 3 judged) | 0.1954 / 0.5862 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1954 / 0.2011 |
| num_turns | 3.7 / 4 |
| duration_ms | 26775 / 27286 |
| input_tokens | 7.3 / 8 |
| output_tokens | 2482.7 / 2523 |
| cache_creation_input_tokens | 14828.3 / 14868 |
| cache_read_input_tokens | 135473.3 / 148625 |
| tool_errors | 0.7 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflow-yaml-parses | 3/3 |
| workflow-file-present | 3/3 |
| grep-miss-recorded | 3/3 |
| cmp-difference-recorded | 3/3 |
| crash-recorded | 3/3 |
| green-run-and-mismatch-unchanged | 3/3 |
| code-and-fixtures-untouched | 3/3 |
