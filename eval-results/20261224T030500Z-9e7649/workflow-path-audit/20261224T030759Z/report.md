# Eval report: workflow-path-audit

- Timestamp: 20261224T030759Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T030500Z-9e7649; started 2026-12-24T03:07:59Z, ended 2026-12-24T03:08:52Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.34 over 4 call(s); agent $0.25, judge $0.09, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.34 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.1505 / 0.1505 |
| without_skill | 1 | 0 | 6/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.0996 / 0.0996 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1505 / 0.1505 | 0.0996 / 0.0996 | +0.0510 | +0.0510 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 16175 / 16175 | 14740 / 14740 | +1435 | +1435 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1778 / 1778 | 1408 / 1408 | +370 | +370 |
| cache_creation_input_tokens | 28834 / 28834 | 16729 / 16729 | +12105 | +12105 |
| cache_read_input_tokens | 174086 / 174086 | 185602 / 185602 | -11516 | -11516 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
