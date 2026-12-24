# Eval report: workflow-path-audit

- Timestamp: 20261224T001524Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T001116Z-3bf8b3; started 2026-12-24T00:15:24Z, ended 2026-12-24T00:17:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.33, judge $0.11, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.2 (9.2 to 9.2, 1 judged) | 0.1992 / 0.1992 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.1304 / 0.1304 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1992 / 0.1992 | 0.1304 / 0.1304 | +0.0688 | +0.0688 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 35972 / 35972 | 35796 / 35796 | +176 | +176 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4937 / 4937 | 4975 / 4975 | -38 | -38 |
| cache_creation_input_tokens | 34009 / 34009 | 16580 / 16580 | +17429 | +17429 |
| cache_read_input_tokens | 137258 / 137258 | 142692 / 142692 | -5434 | -5434 |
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
