# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T125845Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T125111Z-bd9542; started 2026-12-24T12:58:45Z, ended 2026-12-24T13:00:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.67 over 2 call(s); agent $0.67, judge $0.00, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.67 at the legacy rate

## Fixture: nightly-snapshot (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.3856 / 0.3856 |
| without_skill | 1 | 0 | 7/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.2800 / 0.2800 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3856 / 0.3856 | 0.2800 / 0.2800 | +0.1057 | +0.1057 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 44563 / 44563 | 50382 / 50382 | -5819 | -5819 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 5321 / 5321 | 4792 / 4792 | +529 | +529 |
| cache_creation_input_tokens | 31503 / 31503 | 18307 / 18307 | +13196 | +13196 |
| cache_read_input_tokens | 135616 / 135616 | 188075 / 188075 | -52459 | -52459 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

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
