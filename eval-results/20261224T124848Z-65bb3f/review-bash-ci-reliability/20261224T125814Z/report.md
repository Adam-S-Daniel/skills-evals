# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T125814Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124848Z-65bb3f; started 2026-12-24T12:58:14Z, ended 2026-12-24T13:00:20Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.36 over 2 call(s); agent $0.36, judge $0.00, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.35 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.1892 / 0.1892 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.1718 / 0.1718 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1892 / 0.1892 | 0.1718 / 0.1718 | +0.0174 | +0.0174 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 35059 / 35059 | 82642 / 82642 | -47583 | -47583 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 4831 / 4831 | 4912 / 4912 | -81 | -81 |
| cache_creation_input_tokens | 30758 / 30758 | 21175 / 21175 | +9583 | +9583 |
| cache_read_input_tokens | 178604 / 178604 | 223826 / 223826 | -45222 | -45222 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 1/1 | 0/1 |
