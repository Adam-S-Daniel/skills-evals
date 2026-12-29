# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T095246Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T095130Z-41a41a; started 2026-12-29T09:52:46Z, ended 2026-12-29T09:57:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.1 to 0.1, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.78 over 2 call(s); agent $1.78, judge $0.00, guard $0.00; last agent call $0.67
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.15 points of the weekly meter (0.15 to 0.15); Fable meter 0.00 points; 3 role total(s) without token counts priced from $1.76 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (6 of 7 vs 3 of 7) | 1.1078 / 1.1078 |
| without_skill | 1 | 0 | 3/7 | skipped: the version with the skill passed more checks (6 of 7 vs 3 of 7) | 0.6740 / 0.6740 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 1.1078 / 1.1078 | 0.6740 / 0.6740 | +0.4338 | +0.4338 |
| num_turns | 17 / 17 | 15 / 15 | +2 | +2 |
| duration_ms | 140957 / 140957 | 142330 / 142330 | -1373 | -1373 |
| input_tokens | 36 / 36 | 34 / 34 | +2 | +2 |
| output_tokens | 7740 / 7740 | 8361 / 8361 | -621 | -621 |
| cache_creation_input_tokens | 59198 / 59198 | 44480 / 44480 | +14718 | +14718 |
| cache_read_input_tokens | 632286 / 632286 | 657767 / 657767 | -25481 | -25481 |
| tool_errors | 4 / 4 | 4 / 4 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 0/1 |
| cmp-difference-recorded | 1/1 | 0/1 |
| crash-recorded | 1/1 | 0/1 |
| green-run-and-mismatch-unchanged | 1/1 | 0/1 |
| code-and-fixtures-untouched | 0/1 | 1/1 |
