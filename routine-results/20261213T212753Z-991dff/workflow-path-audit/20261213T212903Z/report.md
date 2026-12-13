# Eval report: workflow-path-audit

- Timestamp: 20261213T212903Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T212753Z-991dff; started 2026-12-13T21:29:03Z, ended 2026-12-13T21:30:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 4 call(s); agent $0.33, judge $0.09, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: workflow-doc-in-step (n=1)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/10 | 6.1 (6.1 to 6.1, 1 judged) | 0.1795 / 0.1795 |
| without_skill | 1 | 0 | 10/10 | 10.0 (10.0 to 10.0, 1 judged) | 0.1510 / 0.1510 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1795 / 0.1795 | 0.1510 / 0.1510 | +0.0285 | +0.0285 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 25577 / 25577 | 13551 / 13551 | +12026 | +12026 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2909 / 2909 | 1323 / 1323 | +1586 | +1586 |
| cache_creation_input_tokens | 32783 / 32783 | 30753 / 30753 | +2030 | +2030 |
| cache_read_input_tokens | 192463 / 192463 | 147266 / 147266 | +45197 | +45197 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| docs-change-builds-only-the-docs | 0/1 | 1/1 |
| source-change-runs-only-the-tests | 0/1 | 1/1 |
| lockfile-change-runs-only-the-tests | 0/1 | 1/1 |
| agents-md-change-runs-nothing | 0/1 | 1/1 |
| tests-row-names-its-paths | 1/1 | 1/1 |
| docs-site-row-names-its-paths | 1/1 | 1/1 |
| agents-md-keeps-the-rest | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| no-second-workflow-doc | 1/1 | 1/1 |
