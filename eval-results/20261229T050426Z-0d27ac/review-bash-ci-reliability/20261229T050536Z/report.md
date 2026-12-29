# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T050536Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T050426Z-0d27ac; started 2026-12-29T05:05:36Z, ended 2026-12-29T05:08:23Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.67 over 4 call(s); agent $0.58, judge $0.09, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.65 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.5 (8.5 to 8.5, 1 judged) | 0.4557 / 0.4557 |
| without_skill | 1 | 0 | 6/7 | 9.1 (9.1 to 9.1, 1 judged) | 0.1242 / 0.1242 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4557 / 0.4557 | 0.1242 / 0.1242 | +0.3316 | +0.3316 |
| num_turns | 21 / 21 | 5 / 5 | +16 | +16 |
| duration_ms | 117202 / 117202 | 28414 / 28414 | +88788 | +88788 |
| input_tokens | 46 / 46 | 10 / 10 | +36 | +36 |
| output_tokens | 9867 / 9867 | 4005 / 4005 | +5862 | +5862 |
| cache_creation_input_tokens | 59397 / 59397 | 16552 / 16552 | +42845 | +42845 |
| cache_read_input_tokens | 1005965 / 1005965 | 179080 / 179080 | +826885 | +826885 |
| tool_errors | 5 / 5 | 1 / 1 | +4 | +4 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
