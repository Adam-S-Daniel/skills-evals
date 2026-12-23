# Eval report: workflow-path-audit

- Timestamp: 20261223T200607Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T200504Z-c7790f; started 2026-12-23T20:06:07Z, ended 2026-12-23T20:07:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.35 over 4 call(s); agent $0.26, judge $0.09, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.35 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.4 (9.4 to 9.4, 1 judged) | 0.1477 / 0.1477 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.1087 / 0.1087 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1477 / 0.1477 | 0.1087 / 0.1087 | +0.0391 | +0.0391 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 14707 / 14707 | 18181 / 18181 | -3474 | -3474 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1689 / 1689 | 1947 / 1947 | -258 | -258 |
| cache_creation_input_tokens | 28325 / 28325 | 17639 / 17639 | +10686 | +10686 |
| cache_read_input_tokens | 174947 / 174947 | 186084 / 186084 | -11137 | -11137 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
