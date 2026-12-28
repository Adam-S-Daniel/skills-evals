# Eval report: workflow-path-audit

- Timestamp: 20261228T215340Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T215227Z-07599d; started 2026-12-28T21:53:40Z, ended 2026-12-28T21:54:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.03 to 0.03, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 4 call(s); agent $0.25, judge $0.08, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.1487 / 0.1487 |
| without_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.0980 / 0.0980 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1487 / 0.1487 | 0.0980 / 0.0980 | +0.0507 | +0.0507 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 14356 / 14356 | 14717 / 14717 | -361 | -361 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1689 / 1689 | 1750 / 1750 | -61 | -61 |
| cache_creation_input_tokens | 28586 / 28586 | 15504 / 15504 | +13082 | +13082 |
| cache_read_input_tokens | 174732 / 174732 | 184726 / 184726 | -9994 | -9994 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
