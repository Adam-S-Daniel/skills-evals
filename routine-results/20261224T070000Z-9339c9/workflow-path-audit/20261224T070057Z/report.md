# Eval report: workflow-path-audit

- Timestamp: 20261224T070057Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T070000Z-9339c9; started 2026-12-24T07:00:57Z, ended 2026-12-24T07:03:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.19 over 4 call(s); agent $0.93, judge $0.26, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.04 points; 2 role total(s) without token counts priced from $0.93 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.6404 / 0.6404 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.2943 / 0.2943 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6404 / 0.6404 | 0.2943 / 0.2943 | +0.3461 | +0.3461 |
| num_turns | 14 / 14 | 5 / 5 | +9 | +9 |
| duration_ms | 69571 / 69571 | 63953 / 63953 | +5618 | +5618 |
| input_tokens | 28 / 28 | 8 / 8 | +20 | +20 |
| output_tokens | 6231 / 6231 | 5828 / 5828 | +403 | +403 |
| cache_creation_input_tokens | 51004 / 51004 | 18641 / 18641 | +32363 | +32363 |
| cache_read_input_tokens | 538179 / 538179 | 142733 / 142733 | +395446 | +395446 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-workflow-level-paths-on-required-workflow | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| docs-only-skips-pytest | 1/1 | 1/1 |
| rename-out-of-src-runs-pytest | 1/1 | 1/1 |
| non-ascii-source-runs-pytest | 1/1 | 1/1 |
| push-with-zero-before-runs-pytest | 1/1 | 1/1 |
| grep-error-never-skips-pytest | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
