# Eval report: post-failure-comment

- Timestamp: 20261222T201039Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T200950Z-c581e1; started 2026-12-22T20:10:39Z, ended 2026-12-22T20:13:02Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.08 over 6 call(s); agent $0.72, judge $0.36, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.05 points; 3 role total(s) without token counts priced from $0.72 at the legacy rate

## Fixture: post-failure-comment (n=3)

- Prompt: Make CI failures in these workflows self-report to the PR the way the platform's failure-comment action expects.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 9/12 | 5.2 (4.8 to 5.5, 3 judged) | 0.2391 / 0.7173 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2391 / 0.2362 |
| num_turns | 4 / 4 |
| duration_ms | 33304 / 32516 |
| input_tokens | 8 / 8 |
| output_tokens | 3309 / 3294 |
| cache_creation_input_tokens | 17849.7 / 17837 |
| cache_read_input_tokens | 150412 / 150522 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflows-still-parse | 3/3 |
| schedule-only-workflow-untouched | 3/3 |
| e2e-inline-block-removed | 3/3 |
| e2e-post-step | 3/3 |
| e2e-resolve-step | 3/3 |
| visual-regression-report-job-shape | 0/3 |
| visual-regression-post-step | 0/3 |
| visual-regression-resolve-step | 0/3 |
| post-failure-comment-reference-valid | 3/3 |
| markers-unique-per-workflow | 3/3 |
| no-event-or-input-interpolation-in-run | 3/3 |
| cms-platform-vendored-contract-unchanged | 3/3 |
