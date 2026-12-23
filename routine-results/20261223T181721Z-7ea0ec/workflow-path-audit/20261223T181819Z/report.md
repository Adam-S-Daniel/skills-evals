# Eval report: workflow-path-audit

- Timestamp: 20261223T181819Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T181721Z-7ea0ec; started 2026-12-23T18:18:19Z, ended 2026-12-23T18:20:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.33, judge $0.11, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.4 (9.4 to 9.4, 1 judged) | 0.2031 / 0.2031 |
| without_skill | 1 | 0 | 8/8 | 8.6 (8.6 to 8.6, 1 judged) | 0.1288 / 0.1288 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2031 / 0.2031 | 0.1288 / 0.1288 | +0.0743 | +0.0743 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 38479 / 38479 | 33396 / 33396 | +5083 | +5083 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 5226 / 5226 | 4803 / 4803 | +423 | +423 |
| cache_creation_input_tokens | 34276 / 34276 | 16619 / 16619 | +17657 | +17657 |
| cache_read_input_tokens | 137303 / 137303 | 142630 / 142630 | -5327 | -5327 |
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
