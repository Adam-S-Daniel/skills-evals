# Eval report: workflow-path-audit

- Timestamp: 20261223T165049Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T164956Z-6e1fd9; started 2026-12-23T16:50:49Z, ended 2026-12-23T16:52:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.33, judge $0.11, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.1674 / 0.1674 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.1604 / 0.1604 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1674 / 0.1674 | 0.1604 / 0.1604 | +0.0069 | +0.0069 |
| num_turns | 5 / 5 | 6 / 6 | -1 | -1 |
| duration_ms | 30380 / 30380 | 41014 / 41014 | -10634 | -10634 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 3950 / 3950 | 5947 / 5947 | -1997 | -1997 |
| cache_creation_input_tokens | 27687 / 27687 | 19402 / 19402 | +8285 | +8285 |
| cache_read_input_tokens | 171065 / 171065 | 233300 / 233300 | -62235 | -62235 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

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
