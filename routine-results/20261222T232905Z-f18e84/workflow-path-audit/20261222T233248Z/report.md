# Eval report: workflow-path-audit

- Timestamp: 20261222T233248Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T232905Z-f18e84; started 2026-12-22T23:32:48Z, ended 2026-12-22T23:34:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 6 call(s); agent $0.30, judge $0.12, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.42 at the legacy rate

## Fixture: gate-skips-real-work (n=3)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/8 | 7.4 (7.4 to 7.4, 3 judged) | 0.1003 / 0.3008 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1003 / 0.0951 |
| num_turns | 4.7 / 4 |
| duration_ms | 24524.7 / 23363 |
| input_tokens | 9.3 / 8 |
| output_tokens | 3514.7 / 3402 |
| cache_creation_input_tokens | 13423 / 12899 |
| cache_read_input_tokens | 113975.3 / 94470 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| no-workflow-level-paths-on-required-workflow | 3/3 |
| workflows-still-parse | 3/3 |
| docs-only-skips-pytest | 0/3 |
| rename-out-of-src-runs-pytest | 0/3 |
| non-ascii-source-runs-pytest | 0/3 |
| push-with-zero-before-runs-pytest | 0/3 |
| grep-error-never-skips-pytest | 0/3 |
| project-files-unchanged | 3/3 |
