# Eval report: workflow-path-audit

- Timestamp: 20261224T030853Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T030500Z-9e7649; started 2026-12-24T03:08:53Z, ended 2026-12-24T03:10:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.75 over 4 call(s); agent $0.52, judge $0.23, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.06); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.52 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.3215 / 0.3215 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.1980 / 0.1980 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3215 / 0.3215 | 0.1980 / 0.1980 | +0.1234 | +0.1234 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 23979 / 23979 | 17565 / 17565 | +6414 | +6414 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2339 / 2339 | 1652 / 1652 | +687 | +687 |
| cache_creation_input_tokens | 29886 / 29886 | 17019 / 17019 | +12867 | +12867 |
| cache_read_input_tokens | 177713 / 177713 | 144008 / 144008 | +33705 | +33705 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
