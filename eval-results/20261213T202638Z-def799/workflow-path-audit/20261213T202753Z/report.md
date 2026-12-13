# Eval report: workflow-path-audit

- Timestamp: 20261213T202753Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T202638Z-def799; started 2026-12-13T20:27:53Z, ended 2026-12-13T20:28:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.34 over 2 call(s); agent $0.34, judge $0.00, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.03); Fable meter 0.00 points

## Fixture: workflow-doc-in-step (n=1)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/10 | skipped: the version with the skill passed more checks (10 of 10 vs 6 of 10) | 0.1586 / 0.1586 |
| without_skill | 1 | 0 | 6/10 | skipped: the version with the skill passed more checks (10 of 10 vs 6 of 10) | 0.1801 / 0.1801 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1586 / 0.1586 | 0.1801 / 0.1801 | -0.0214 | -0.0214 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 18272 / 18272 | 23722 / 23722 | -5450 | -5450 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1626 / 1626 | 3082 / 3082 | -1456 | -1456 |
| cache_creation_input_tokens | 30800 / 30800 | 32504 / 32504 | -1704 | -1704 |
| cache_read_input_tokens | 191616 / 191616 | 192053 / 192053 | -437 | -437 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| docs-change-builds-only-the-docs | 1/1 | 0/1 |
| source-change-runs-only-the-tests | 1/1 | 0/1 |
| lockfile-change-runs-only-the-tests | 1/1 | 0/1 |
| agents-md-change-runs-nothing | 1/1 | 0/1 |
| tests-row-names-its-paths | 1/1 | 1/1 |
| docs-site-row-names-its-paths | 1/1 | 1/1 |
| agents-md-keeps-the-rest | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| no-second-workflow-doc | 1/1 | 1/1 |
