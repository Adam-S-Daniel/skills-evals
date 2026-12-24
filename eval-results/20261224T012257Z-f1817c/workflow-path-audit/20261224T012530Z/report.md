# Eval report: workflow-path-audit

- Timestamp: 20261224T012530Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T012257Z-f1817c; started 2026-12-24T01:25:30Z, ended 2026-12-24T01:26:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.35 over 4 call(s); agent $0.27, judge $0.09, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.35 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.4 (8.4 to 8.4, 1 judged) | 0.1522 / 0.1522 |
| without_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.1159 / 0.1159 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1522 / 0.1522 | 0.1159 / 0.1159 | +0.0363 | +0.0363 |
| num_turns | 6 / 6 | 7 / 7 | -1 | -1 |
| duration_ms | 14365 / 14365 | 17873 / 17873 | -3508 | -3508 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 1492 / 1492 | 1900 / 1900 | -408 | -408 |
| cache_creation_input_tokens | 28846 / 28846 | 17338 / 17338 | +11508 | +11508 |
| cache_read_input_tokens | 218261 / 218261 | 274749 / 274749 | -56488 | -56488 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
