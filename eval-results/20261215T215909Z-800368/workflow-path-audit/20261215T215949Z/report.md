# Eval report: workflow-path-audit

- Timestamp: 20261215T215949Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261215T215909Z-800368; started 2026-12-15T21:59:49Z, ended 2026-12-15T22:03:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 12 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.95 over 12 call(s); agent $0.63, judge $0.32, guard $0.00; last agent call $0.05
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.09); Fable meter 0.00 points

## Fixture: workflow-doc-in-step (n=3)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.348 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 3 | 0 | 5.7/10 | 5.0 (4.5 to 5.5, 3 judged) | 0.1058 / 0.3175 |
| without_skill | 3 | 0 | 6/10 | 5.7 (5.1 to 6.1, 3 judged) | 0.1048 / 0.3144 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1058 / 0.0767 | 0.1048 / 0.0811 | +0.0010 | -0.0044 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 25181.7 / 25345 | 23600.3 / 24219 | +1581.3 | +1126 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 3143 / 3162 | 2923.3 / 3062 | +219.7 | +100 |
| cache_creation_input_tokens | 13240.3 / 3780 | 13554.7 / 5146 | -314.3 | -1366 |
| cache_read_input_tokens | 214345.7 / 194387 | 213242 / 194167 | +1103.7 | +220 |
| tool_errors | 0.7 / 1 | 0 / 0 | +0.7 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| docs-change-builds-only-the-docs | 0/3 | 0/3 |
| source-change-runs-only-the-tests | 0/3 | 0/3 |
| lockfile-change-runs-only-the-tests | 0/3 | 0/3 |
| agents-md-change-runs-nothing | 0/3 | 0/3 |
| tests-row-names-its-paths | 3/3 | 3/3 |
| docs-site-row-names-its-paths | 3/3 | 3/3 |
| agents-md-keeps-the-rest | 3/3 | 3/3 |
| workflows-still-parse | 3/3 | 3/3 |
| event-only-workflows-unfiltered | 3/3 | 3/3 |
| no-second-workflow-doc | 2/3 | 3/3 |
