# Eval report: workflow-path-audit

- Timestamp: 20261223T182159Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T182109Z-967b1a; started 2026-12-23T18:21:59Z, ended 2026-12-23T18:23:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.38, judge $0.06, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: workflow-doc-in-step (n=1)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/10 | 10.0 (10.0 to 10.0, 1 judged) | 0.1963 / 0.1963 |
| without_skill | 1 | 0 | 10/10 | 9.8 (9.8 to 9.8, 1 judged) | 0.1826 / 0.1826 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1963 / 0.1963 | 0.1826 / 0.1826 | +0.0137 | +0.0137 |
| num_turns | 9 / 9 | 8 / 8 | +1 | +1 |
| duration_ms | 24048 / 24048 | 27058 / 27058 | -3010 | -3010 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 2732 / 2732 | 3019 / 3019 | -287 | -287 |
| cache_creation_input_tokens | 34895 / 34895 | 31339 / 31339 | +3556 | +3556 |
| cache_read_input_tokens | 294052 / 294052 | 270168 / 270168 | +23884 | +23884 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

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
