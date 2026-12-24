# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T125218Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T125111Z-bd9542; started 2026-12-24T12:52:18Z, ended 2026-12-24T12:54:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.68 over 2 call(s); agent $0.68, judge $0.00, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.68 at the legacy rate

## Fixture: nightly-snapshot (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.3829 / 0.3829 |
| without_skill | 1 | 0 | 7/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.2928 / 0.2928 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3829 / 0.3829 | 0.2928 / 0.2928 | +0.0901 | +0.0901 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 54758 / 54758 | 46068 / 46068 | +8690 | +8690 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 5235 / 5235 | 5577 / 5577 | -342 | -342 |
| cache_creation_input_tokens | 31350 / 31350 | 18937 / 18937 | +12413 | +12413 |
| cache_read_input_tokens | 136834 / 136834 | 148666 / 148666 | -11832 | -11832 |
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
