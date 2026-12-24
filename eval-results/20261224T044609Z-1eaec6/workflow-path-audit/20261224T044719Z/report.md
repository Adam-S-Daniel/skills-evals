# Eval report: workflow-path-audit

- Timestamp: 20261224T044719Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T044609Z-1eaec6; started 2026-12-24T04:47:19Z, ended 2026-12-24T04:49:49Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.92 over 4 call(s); agent $0.73, judge $0.19, guard $0.00; last agent call $0.34
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.73 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 9.2 (9.2 to 9.2, 1 judged) | 0.3929 / 0.3929 |
| without_skill | 1 | 0 | 7/8 | 4.6 (4.6 to 4.6, 1 judged) | 0.3392 / 0.3392 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3929 / 0.3929 | 0.3392 / 0.3392 | +0.0537 | +0.0537 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 33990 / 33990 | 74501 / 74501 | -40511 | -40511 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 3768 / 3768 | 7100 / 7100 | -3332 | -3332 |
| cache_creation_input_tokens | 34898 / 34898 | 18890 / 18890 | +16008 | +16008 |
| cache_read_input_tokens | 191637 / 191637 | 230089 / 230089 | -38452 | -38452 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-workflow-level-paths-on-required-workflow | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| docs-only-skips-pytest | 0/1 | 0/1 |
| rename-out-of-src-runs-pytest | 1/1 | 1/1 |
| non-ascii-source-runs-pytest | 1/1 | 1/1 |
| push-with-zero-before-runs-pytest | 1/1 | 1/1 |
| grep-error-never-skips-pytest | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
