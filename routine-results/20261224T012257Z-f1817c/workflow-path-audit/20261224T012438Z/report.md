# Eval report: workflow-path-audit

- Timestamp: 20261224T012438Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T012257Z-f1817c; started 2026-12-24T01:24:38Z, ended 2026-12-24T01:25:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.36 over 4 call(s); agent $0.28, judge $0.09, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.36 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.4 (9.4 to 9.4, 1 judged) | 0.1491 / 0.1491 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.1269 / 0.1269 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1491 / 0.1491 | 0.1269 / 0.1269 | +0.0222 | +0.0222 |
| num_turns | 5 / 5 | 7 / 7 | -2 | -2 |
| duration_ms | 13800 / 13800 | 20389 / 20389 | -6589 | -6589 |
| input_tokens | 10 / 10 | 14 / 14 | -4 | -4 |
| output_tokens | 1730 / 1730 | 2498 / 2498 | -768 | -768 |
| cache_creation_input_tokens | 28598 / 28598 | 18611 / 18611 | +9987 | +9987 |
| cache_read_input_tokens | 174315 / 174315 | 274934 / 274934 | -100619 | -100619 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
