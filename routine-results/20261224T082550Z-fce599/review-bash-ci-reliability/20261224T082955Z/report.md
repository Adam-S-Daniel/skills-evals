# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T082955Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T082550Z-fce599; started 2026-12-24T08:29:55Z, ended 2026-12-24T08:31:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.73 over 2 call(s); agent $0.73, judge $0.00, guard $0.00; last agent call $0.26
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.73 at the legacy rate

## Fixture: nightly-snapshot (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.4710 / 0.4710 |
| without_skill | 1 | 0 | 7/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.2639 / 0.2639 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4710 / 0.4710 | 0.2639 / 0.2639 | +0.2071 | +0.2071 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 68043 / 68043 | 38847 / 38847 | +29196 | +29196 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 7755 / 7755 | 4700 / 4700 | +3055 | +3055 |
| cache_creation_input_tokens | 34901 / 34901 | 17664 / 17664 | +17237 | +17237 |
| cache_read_input_tokens | 183185 / 183185 | 142691 / 142691 | +40494 | +40494 |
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
