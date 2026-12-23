# Eval report: workflow-path-audit

- Timestamp: 20261223T002950Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261223T002721Z-147577; started 2026-12-23T00:29:50Z, ended 2026-12-23T00:31:05Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.24 to 0.24, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 6 call(s); agent $0.30, judge $0.09, guard $0.00; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.40 at the legacy rate

## Fixture: workflow-doc-in-step (n=3)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 10/10 | 10.0 (9.9 to 10.0, 3 judged) | 0.1014 / 0.3043 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1014 / 0.1034 |
| num_turns | 6.3 / 6 |
| duration_ms | 18271.7 / 18231 |
| input_tokens | 12 / 12 |
| output_tokens | 2354.7 / 2505 |
| cache_creation_input_tokens | 15478.3 / 15641 |
| cache_read_input_tokens | 159400 / 158980 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| docs-change-builds-only-the-docs | 3/3 |
| source-change-runs-only-the-tests | 3/3 |
| lockfile-change-runs-only-the-tests | 3/3 |
| agents-md-change-runs-nothing | 3/3 |
| tests-row-names-its-paths | 3/3 |
| docs-site-row-names-its-paths | 3/3 |
| agents-md-keeps-the-rest | 3/3 |
| workflows-still-parse | 3/3 |
| event-only-workflows-unfiltered | 3/3 |
| no-second-workflow-doc | 3/3 |
