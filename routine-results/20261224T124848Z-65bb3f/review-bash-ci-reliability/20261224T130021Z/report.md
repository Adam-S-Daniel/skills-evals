# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T130021Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124848Z-65bb3f; started 2026-12-24T13:00:21Z, ended 2026-12-24T13:04:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.59, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.58 over 4 call(s); agent $1.34, judge $0.24, guard $0.00; last agent call $0.91
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.13 points of the weekly meter (0.12 to 0.13); Fable meter 0.03 points; 3 role total(s) without token counts priced from $1.33 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-opus-5-6, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.4337 / 0.4337 |
| without_skill | 1 | 0 | 6/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.9100 / 0.9100 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4337 / 0.4337 | 0.9100 / 0.9100 | -0.4763 | -0.4763 |
| num_turns | 6 / 6 | 15 / 15 | -9 | -9 |
| duration_ms | 82354 / 82354 | 112920 / 112920 | -30566 | -30566 |
| input_tokens | 12 / 12 | 32 / 32 | -20 | -20 |
| output_tokens | 5648 / 5648 | 7643 / 7643 | -1995 | -1995 |
| cache_creation_input_tokens | 34858 / 34858 | 41710 / 41710 | -6852 | -6852 |
| cache_read_input_tokens | 139694 / 139694 | 584876 / 584876 | -445182 | -445182 |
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
