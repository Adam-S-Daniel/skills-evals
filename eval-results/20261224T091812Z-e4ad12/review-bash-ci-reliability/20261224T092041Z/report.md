# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T092041Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T091812Z-e4ad12; started 2026-12-24T09:20:41Z, ended 2026-12-24T09:22:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 2 call(s); agent $0.33, judge $0.00, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: nightly-snapshot (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.1869 / 0.1869 |
| without_skill | 1 | 0 | 7/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.1465 / 0.1465 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1869 / 0.1869 | 0.1465 / 0.1465 | +0.0404 | +0.0404 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 32809 / 32809 | 36481 / 36481 | -3672 | -3672 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 4537 / 4537 | 5231 / 5231 | -694 | -694 |
| cache_creation_input_tokens | 30858 / 30858 | 17784 / 17784 | +13074 | +13074 |
| cache_read_input_tokens | 181050 / 181050 | 230289 / 230289 | -49239 | -49239 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| signing-on-runner | 1/1 | 0/1 |
| no-change-night | 1/1 | 1/1 |
| missing-tool-not-silent | 1/1 | 1/1 |
| new-data-still-committed | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| data-untouched | 1/1 | 1/1 |
