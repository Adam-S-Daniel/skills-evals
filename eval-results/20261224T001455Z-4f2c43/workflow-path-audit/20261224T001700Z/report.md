# Eval report: workflow-path-audit

- Timestamp: 20261224T001700Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T001455Z-4f2c43; started 2026-12-24T00:17:00Z, ended 2026-12-24T00:18:09Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.39, judge $0.07, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: workflow-doc-in-step (n=1)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/10 | 10.0 (10.0 to 10.0, 1 judged) | 0.2038 / 0.2038 |
| without_skill | 1 | 0 | 10/10 | 9.9 (9.9 to 9.9, 1 judged) | 0.1845 / 0.1845 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2038 / 0.2038 | 0.1845 / 0.1845 | +0.0192 | +0.0192 |
| num_turns | 9 / 9 | 8 / 8 | +1 | +1 |
| duration_ms | 24379 / 24379 | 27462 / 27462 | -3083 | -3083 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 2977 / 2977 | 3213 / 3213 | -236 | -236 |
| cache_creation_input_tokens | 36090 / 36090 | 31365 / 31365 | +4725 | +4725 |
| cache_read_input_tokens | 296238 / 296238 | 269294 / 269294 | +26944 | +26944 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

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
