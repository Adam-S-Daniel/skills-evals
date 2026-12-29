# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T075737Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T075630Z-414fb2; started 2026-12-29T07:57:37Z, ended 2026-12-29T08:01:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.87 over 4 call(s); agent $1.62, judge $0.25, guard $0.00; last agent call $1.01
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.15 points of the weekly meter (0.15 to 0.15); Fable meter 0.03 points; 4 role total(s) without token counts priced from $1.62 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6, claude-sonnet-5-6; without_skill=claude-opus-5-6, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.9 (8.9 to 8.9, 1 judged) | 0.6137 / 0.6137 |
| without_skill | 1 | 0 | 6/7 | 8.1 (8.1 to 8.1, 1 judged) | 1.0099 / 1.0099 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6137 / 0.6137 | 1.0099 / 1.0099 | -0.3962 | -0.3962 |
| num_turns | 6 / 6 | 16 / 16 | -10 | -10 |
| duration_ms | 78748 / 78748 | 144096 / 144096 | -65348 | -65348 |
| input_tokens | 12 / 12 | 36 / 36 | -24 | -24 |
| output_tokens | 4248 / 4248 | 7335 / 7335 | -3087 | -3087 |
| cache_creation_input_tokens | 33830 / 33830 | 45833 / 45833 | -12003 | -12003 |
| cache_read_input_tokens | 138904 / 138904 | 671248 / 671248 | -532344 | -532344 |
| tool_errors | 0 / 0 | 7 / 7 | -7 | -7 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
