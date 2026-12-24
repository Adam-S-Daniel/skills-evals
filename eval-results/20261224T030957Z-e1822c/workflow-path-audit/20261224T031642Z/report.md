# Eval report: workflow-path-audit

- Timestamp: 20261224T031642Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T030957Z-e1822c; started 2026-12-24T03:16:42Z, ended 2026-12-24T03:17:45Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.38, judge $0.07, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: workflow-doc-in-step (n=1)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/10 | 10.0 (10.0 to 10.0, 1 judged) | 0.2029 / 0.2029 |
| without_skill | 1 | 0 | 10/10 | 9.8 (9.8 to 9.8, 1 judged) | 0.1803 / 0.1803 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2029 / 0.2029 | 0.1803 / 0.1803 | +0.0226 | +0.0226 |
| num_turns | 9 / 9 | 7 / 7 | +2 | +2 |
| duration_ms | 22362 / 22362 | 25600 / 25600 | -3238 | -3238 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 3008 / 3008 | 2948 / 2948 | +60 | +60 |
| cache_creation_input_tokens | 35808 / 35808 | 30967 / 30967 | +4841 | +4841 |
| cache_read_input_tokens | 295136 / 295136 | 268997 / 268997 | +26139 | +26139 |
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
