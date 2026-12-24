# Eval report: workflow-path-audit

- Timestamp: 20261224T070630Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T070000Z-9339c9; started 2026-12-24T07:06:30Z, ended 2026-12-24T07:08:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.90 over 4 call(s); agent $0.64, judge $0.26, guard $0.00; last agent call $0.27
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.04 points; 2 role total(s) without token counts priced from $0.64 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 9.2 (9.2 to 9.2, 1 judged) | 0.3695 / 0.3695 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.2712 / 0.2712 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3695 / 0.3695 | 0.2712 / 0.2712 | +0.0983 | +0.0983 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 34880 / 34880 | 50381 / 50381 | -15501 | -15501 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 3945 / 3945 | 5208 / 5208 | -1263 | -1263 |
| cache_creation_input_tokens | 32785 / 32785 | 17333 / 17333 | +15452 | +15452 |
| cache_read_input_tokens | 141585 / 141585 | 141739 / 141739 | -154 | -154 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-workflow-level-paths-on-required-workflow | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| docs-only-skips-pytest | 0/1 | 1/1 |
| rename-out-of-src-runs-pytest | 1/1 | 1/1 |
| non-ascii-source-runs-pytest | 1/1 | 1/1 |
| push-with-zero-before-runs-pytest | 1/1 | 1/1 |
| grep-error-never-skips-pytest | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
