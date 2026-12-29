# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T072656Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T072551Z-330185; started 2026-12-29T07:26:56Z, ended 2026-12-29T07:28:27Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 2 call(s); agent $0.47, judge $0.00, guard $0.00; last agent call $0.30
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.1703 / 0.1703 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.3018 / 0.3018 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1703 / 0.1703 | 0.3018 / 0.3018 | -0.1315 | -0.1315 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 26069 / 26069 | 54424 / 54424 | -28355 | -28355 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 3542 / 3542 | 4771 / 4771 | -1229 | -1229 |
| cache_creation_input_tokens | 29315 / 29315 | 20342 / 20342 | +8973 | +8973 |
| cache_read_input_tokens | 176025 / 176025 | 223320 / 223320 | -47295 | -47295 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 1/1 | 0/1 |
