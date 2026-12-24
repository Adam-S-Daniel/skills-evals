# Eval report: workflow-path-audit

- Timestamp: 20261224T075832Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T075727Z-0d0b7a; started 2026-12-24T07:58:32Z, ended 2026-12-24T08:01:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.02 over 4 call(s); agent $0.75, judge $0.28, guard $0.00; last agent call $0.36
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.04 points; 2 role total(s) without token counts priced from $0.75 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.4 (9.4 to 9.4, 1 judged) | 0.3855 / 0.3855 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.3596 / 0.3596 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3855 / 0.3855 | 0.3596 / 0.3596 | +0.0259 | +0.0259 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 36299 / 36299 | 66739 / 66739 | -30440 | -30440 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 4233 / 4233 | 6369 / 6369 | -2136 | -2136 |
| cache_creation_input_tokens | 34061 / 34061 | 24262 / 24262 | +9799 | +9799 |
| cache_read_input_tokens | 141695 / 141695 | 190309 / 190309 | -48614 | -48614 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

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
