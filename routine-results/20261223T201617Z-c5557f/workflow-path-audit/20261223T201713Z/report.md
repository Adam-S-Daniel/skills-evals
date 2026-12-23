# Eval report: workflow-path-audit

- Timestamp: 20261223T201713Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T201617Z-c5557f; started 2026-12-23T20:17:13Z, ended 2026-12-23T20:18:19Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.37, judge $0.06, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: workflow-doc-in-step (n=1)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/10 | 9.8 (9.8 to 9.8, 1 judged) | 0.1915 / 0.1915 |
| without_skill | 1 | 0 | 10/10 | 10.0 (10.0 to 10.0, 1 judged) | 0.1804 / 0.1804 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1915 / 0.1915 | 0.1804 / 0.1804 | +0.0111 | +0.0111 |
| num_turns | 8 / 8 | 9 / 9 | -1 | -1 |
| duration_ms | 22552 / 22552 | 21913 / 21913 | +639 | +639 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 2612 / 2612 | 2568 / 2568 | +44 | +44 |
| cache_creation_input_tokens | 35218 / 35218 | 32890 / 32890 | +2328 | +2328 |
| cache_read_input_tokens | 244316 / 244316 | 231044 / 231044 | +13272 | +13272 |
| tool_errors | 3 / 3 | 1 / 1 | +2 | +2 |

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
