# Eval report: workflow-path-audit

- Timestamp: 20261213T105549Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T105438Z-403912; started 2026-12-13T10:55:49Z, ended 2026-12-13T10:57:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.35 to 0.35, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 4 call(s); agent $0.36, judge $0.11, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: workflow-doc-in-step (n=1)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/10 | 7.0 (7.0 to 7.0, 1 judged) | 0.1777 / 0.1777 |
| without_skill | 1 | 0 | 6/10 | 6.5 (6.5 to 6.5, 1 judged) | 0.1786 / 0.1786 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1777 / 0.1777 | 0.1786 / 0.1786 | -0.0010 | -0.0010 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 21808 / 21808 | 25231 / 25231 | -3423 | -3423 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 2564 / 2564 | 2825 / 2825 | -261 | -261 |
| cache_creation_input_tokens | 33132 / 33132 | 32748 / 32748 | +384 | +384 |
| cache_read_input_tokens | 194770 / 194770 | 193829 / 193829 | +941 | +941 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| docs-change-builds-only-the-docs | 0/1 | 0/1 |
| source-change-runs-only-the-tests | 0/1 | 0/1 |
| lockfile-change-runs-only-the-tests | 0/1 | 0/1 |
| agents-md-change-runs-nothing | 0/1 | 0/1 |
| tests-row-names-its-paths | 1/1 | 1/1 |
| docs-site-row-names-its-paths | 1/1 | 1/1 |
| agents-md-keeps-the-rest | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| no-second-workflow-doc | 1/1 | 1/1 |
