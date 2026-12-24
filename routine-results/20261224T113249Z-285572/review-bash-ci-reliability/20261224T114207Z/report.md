# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T114207Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T113249Z-285572; started 2026-12-24T11:42:07Z, ended 2026-12-24T11:43:37Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.56, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 4 call(s); agent $0.32, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.42 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.8 (8.8 to 8.8, 1 judged) | 0.1851 / 0.1851 |
| without_skill | 1 | 0 | 6/7 | 9.1 (9.1 to 9.1, 1 judged) | 0.1362 / 0.1362 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1851 / 0.1851 | 0.1362 / 0.1362 | +0.0489 | +0.0489 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 32742 / 32742 | 32862 / 32862 | -120 | -120 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4739 / 4739 | 4893 / 4893 | -154 | -154 |
| cache_creation_input_tokens | 29989 / 29989 | 17319 / 17319 | +12670 | +12670 |
| cache_read_input_tokens | 177225 / 177225 | 179689 / 179689 | -2464 | -2464 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
