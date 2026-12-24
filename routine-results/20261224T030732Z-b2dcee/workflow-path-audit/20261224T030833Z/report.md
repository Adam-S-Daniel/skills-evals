# Eval report: workflow-path-audit

- Timestamp: 20261224T030833Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T030732Z-b2dcee; started 2026-12-24T03:08:33Z, ended 2026-12-24T03:11:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.99 over 4 call(s); agent $0.73, judge $0.26, guard $0.00; last agent call $0.35
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.07 to 0.08); Fable meter 0.04 points; 2 role total(s) without token counts priced from $0.73 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.3839 / 0.3839 |
| without_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.3461 / 0.3461 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3839 / 0.3839 | 0.3461 / 0.3461 | +0.0378 | +0.0378 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 35863 / 35863 | 67798 / 67798 | -31935 | -31935 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 4147 / 4147 | 5873 / 5873 | -1726 | -1726 |
| cache_creation_input_tokens | 34064 / 34064 | 22613 / 22613 | +11451 | +11451 |
| cache_read_input_tokens | 142047 / 142047 | 238481 / 238481 | -96434 | -96434 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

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
