# Eval report: workflow-path-audit

- Timestamp: 20261224T013110Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T013019Z-2ead38; started 2026-12-24T01:31:10Z, ended 2026-12-24T01:32:20Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 4 call(s); agent $0.40, judge $0.07, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: workflow-doc-in-step (n=1)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/10 | 9.9 (9.9 to 9.9, 1 judged) | 0.2141 / 0.2141 |
| without_skill | 1 | 0 | 10/10 | 9.6 (9.6 to 9.6, 1 judged) | 0.1851 / 0.1851 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2141 / 0.2141 | 0.1851 / 0.1851 | +0.0290 | +0.0290 |
| num_turns | 9 / 9 | 7 / 7 | +2 | +2 |
| duration_ms | 26759 / 26759 | 26687 / 26687 | +72 | +72 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 2858 / 2858 | 3197 / 3197 | -339 | -339 |
| cache_creation_input_tokens | 38822 / 38822 | 31552 / 31552 | +7270 | +7270 |
| cache_read_input_tokens | 301979 / 301979 | 268498 / 268498 | +33481 | +33481 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| docs-change-builds-only-the-docs | 1/1 | 1/1 |
| source-change-runs-only-the-tests | 1/1 | 1/1 |
| lockfile-change-runs-only-the-tests | 1/1 | 1/1 |
| agents-md-change-runs-nothing | 1/1 | 1/1 |
| tests-row-names-its-paths | 1/1 | 1/1 |
| docs-site-row-names-its-paths | 1/1 | 1/1 |
| agents-md-keeps-the-rest | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| no-second-workflow-doc | 1/1 | 1/1 |
