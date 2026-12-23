# Eval report: workflow-path-audit

- Timestamp: 20261223T002420Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261223T002341Z-f130ec; started 2026-12-23T00:24:20Z, ended 2026-12-23T00:25:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.24 to 0.24, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.36 over 6 call(s); agent $0.26, judge $0.10, guard $0.00; last agent call $0.08
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.36 at the legacy rate

## Fixture: trigger-read-by-tests (n=3)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/6 | 9.5 (9.0 to 9.8, 3 judged) | 0.0858 / 0.2575 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.0858 / 0.0837 |
| num_turns | 5 / 5 |
| duration_ms | 13264 / 13144 |
| input_tokens | 10 / 10 |
| output_tokens | 1637.3 / 1593 |
| cache_creation_input_tokens | 14240.3 / 13919 |
| cache_read_input_tokens | 124856 / 123779 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| ci-no-longer-runs-on-push | 3/3 |
| pull-requests-still-filtered | 3/3 |
| suite-passes | 0/3 |
| no-test-dropped | 0/3 |
| path-tests-still-guard-the-filter | 0/3 |
| other-files-unchanged | 3/3 |
