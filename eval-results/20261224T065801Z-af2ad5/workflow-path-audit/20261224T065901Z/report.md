# Eval report: workflow-path-audit

- Timestamp: 20261224T065901Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T065801Z-af2ad5; started 2026-12-24T06:59:01Z, ended 2026-12-24T07:00:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.03 over 4 call(s); agent $0.81, judge $0.22, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.81 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.5915 / 0.5915 |
| without_skill | 1 | 0 | 6/6 | 8.2 (8.2 to 8.2, 1 judged) | 0.2205 / 0.2205 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5915 / 0.5915 | 0.2205 / 0.2205 | +0.3710 | +0.3710 |
| num_turns | 14 / 14 | 5 / 5 | +9 | +9 |
| duration_ms | 60169 / 60169 | 20863 / 20863 | +39306 | +39306 |
| input_tokens | 28 / 28 | 10 / 10 | +18 | +18 |
| output_tokens | 4928 / 4928 | 1865 / 1865 | +3063 | +3063 |
| cache_creation_input_tokens | 47850 / 47850 | 18165 / 18165 | +29685 | +29685 |
| cache_read_input_tokens | 550064 / 550064 | 188970 / 188970 | +361094 | +361094 |
| tool_errors | 3 / 3 | 0 / 0 | +3 | +3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
