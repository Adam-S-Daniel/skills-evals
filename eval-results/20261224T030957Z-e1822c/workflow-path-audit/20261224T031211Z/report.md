# Eval report: workflow-path-audit

- Timestamp: 20261224T031211Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T030957Z-e1822c; started 2026-12-24T03:12:11Z, ended 2026-12-24T03:13:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.37, judge $0.06, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: workflow-doc-in-step (n=1)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/10 | 9.9 (9.9 to 9.9, 1 judged) | 0.2001 / 0.2001 |
| without_skill | 1 | 0 | 10/10 | 10.0 (10.0 to 10.0, 1 judged) | 0.1653 / 0.1653 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2001 / 0.2001 | 0.1653 / 0.1653 | +0.0348 | +0.0348 |
| num_turns | 9 / 9 | 6 / 6 | +3 | +3 |
| duration_ms | 23332 / 23332 | 20735 / 20735 | +2597 | +2597 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 2786 / 2786 | 2400 / 2400 | +386 | +386 |
| cache_creation_input_tokens | 36855 / 36855 | 29795 / 29795 | +7060 | +7060 |
| cache_read_input_tokens | 247508 / 247508 | 220598 / 220598 | +26910 | +26910 |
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
