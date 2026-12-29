# Eval report: workflow-path-audit

- Timestamp: 20261229T001147Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T001037Z-0aedad; started 2026-12-29T00:11:47Z, ended 2026-12-29T00:14:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.05 to 0.05, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.38 over 4 call(s); agent $1.16, judge $0.21, guard $0.00; last agent call $0.53
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.11 to 0.11); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.16 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.6348 / 0.6348 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.5296 / 0.5296 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6348 / 0.6348 | 0.5296 / 0.5296 | +0.1051 | +0.1051 |
| num_turns | 14 / 14 | 19 / 19 | -5 | -5 |
| duration_ms | 74662 / 74662 | 61969 / 61969 | +12693 | +12693 |
| input_tokens | 30 / 30 | 28 / 28 | +2 | +2 |
| output_tokens | 5575 / 5575 | 5572 / 5572 | +3 | +3 |
| cache_creation_input_tokens | 50092 / 50092 | 37899 / 37899 | +12193 | +12193 |
| cache_read_input_tokens | 612045 / 612045 | 574449 / 574449 | +37596 | +37596 |
| tool_errors | 1 / 1 | 3 / 3 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
