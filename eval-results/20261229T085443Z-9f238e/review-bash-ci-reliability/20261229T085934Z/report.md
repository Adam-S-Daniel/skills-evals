# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T085934Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T085443Z-9f238e; started 2026-12-29T08:59:34Z, ended 2026-12-29T09:01:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.33, judge $0.08, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.40 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 9.5 (9.5 to 9.5, 1 judged) | 0.1985 / 0.1985 |
| without_skill | 1 | 0 | 7/7 | 8.6 (8.6 to 8.6, 1 judged) | 0.1276 / 0.1276 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1985 / 0.1985 | 0.1276 / 0.1276 | +0.0709 | +0.0709 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 60658 / 60658 | 43633 / 43633 | +17025 | +17025 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 3603 / 3603 | 4273 / 4273 | -670 | -670 |
| cache_creation_input_tokens | 32806 / 32806 | 16725 / 16725 | +16081 | +16081 |
| cache_read_input_tokens | 223598 / 223598 | 179488 / 179488 | +44110 | +44110 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 1/1 | 1/1 |
