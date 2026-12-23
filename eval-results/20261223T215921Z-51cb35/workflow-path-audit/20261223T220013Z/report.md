# Eval report: workflow-path-audit

- Timestamp: 20261223T220013Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T215921Z-51cb35; started 2026-12-23T22:00:13Z, ended 2026-12-23T22:01:02Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.31 to 0.31, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.34 over 4 call(s); agent $0.25, judge $0.09, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.34 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.1466 / 0.1466 |
| without_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.1039 / 0.1039 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1466 / 0.1466 | 0.1039 / 0.1039 | +0.0426 | +0.0426 |
| num_turns | 5 / 5 | 6 / 6 | -1 | -1 |
| duration_ms | 15116 / 15116 | 15086 / 15086 | +30 | +30 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 1598 / 1598 | 1793 / 1793 | -195 | -195 |
| cache_creation_input_tokens | 28291 / 28291 | 15816 / 15816 | +12475 | +12475 |
| cache_read_input_tokens | 174034 / 174034 | 227234 / 227234 | -53200 | -53200 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
