# Eval report: workflow-path-audit

- Timestamp: 20261222T234044Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T233957Z-424945; started 2026-12-22T23:40:44Z, ended 2026-12-22T23:42:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.75 over 6 call(s); agent $0.50, judge $0.25, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.06); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: trigger-read-by-tests (n=3)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/6 | 9.1 (8.8 to 9.4, 3 judged) | 0.1672 / 0.5017 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1672 / 0.1692 |
| num_turns | 4.7 / 5 |
| duration_ms | 18677 / 19563 |
| input_tokens | 9.3 / 10 |
| output_tokens | 1518 / 1436 |
| cache_creation_input_tokens | 14222.7 / 14443 |
| cache_read_input_tokens | 115223.7 / 124443 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| ci-no-longer-runs-on-push | 3/3 |
| pull-requests-still-filtered | 3/3 |
| suite-passes | 0/3 |
| no-test-dropped | 0/3 |
| path-tests-still-guard-the-filter | 0/3 |
| other-files-unchanged | 3/3 |
