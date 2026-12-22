# Eval report: workflow-path-audit

- Timestamp: 20261222T232945Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T232905Z-f18e84; started 2026-12-22T23:29:45Z, ended 2026-12-22T23:32:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.09 over 6 call(s); agent $0.78, judge $0.31, guard $0.00; last agent call $0.27
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.78 at the legacy rate

## Fixture: gate-skips-real-work (n=3)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/8 | 9.2 (9.2 to 9.2, 3 judged) | 0.2592 / 0.7776 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2592 / 0.2599 |
| num_turns | 5 / 5 |
| duration_ms | 42063.7 / 41344 |
| input_tokens | 10 / 10 |
| output_tokens | 3707 / 3834 |
| cache_creation_input_tokens | 19912 / 19684 |
| cache_read_input_tokens | 128549.7 / 128505 |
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
