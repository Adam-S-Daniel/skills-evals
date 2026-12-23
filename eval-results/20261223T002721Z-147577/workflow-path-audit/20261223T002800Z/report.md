# Eval report: workflow-path-audit

- Timestamp: 20261223T002800Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261223T002721Z-147577; started 2026-12-23T00:28:00Z, ended 2026-12-23T00:29:49Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.24 to 0.24, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.88 over 6 call(s); agent $0.63, judge $0.26, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.63 at the legacy rate

## Fixture: workflow-doc-in-step (n=3)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 10/10 | 9.6 (9.5 to 9.6, 3 judged) | 0.2085 / 0.6254 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2085 / 0.2014 |
| num_turns | 6.3 / 6 |
| duration_ms | 25492.7 / 23837 |
| input_tokens | 11.3 / 12 |
| output_tokens | 2117.7 / 2086 |
| cache_creation_input_tokens | 16996 / 16735 |
| cache_read_input_tokens | 150444.3 / 157617 |
| tool_errors | 0.3 / 0 |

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
