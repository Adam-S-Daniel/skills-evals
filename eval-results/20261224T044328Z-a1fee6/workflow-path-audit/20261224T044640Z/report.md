# Eval report: workflow-path-audit

- Timestamp: 20261224T044640Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T044328Z-a1fee6; started 2026-12-24T04:46:40Z, ended 2026-12-24T04:47:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.75 over 4 call(s); agent $0.54, judge $0.22, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.54 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.3079 / 0.3079 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.2273 / 0.2273 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3079 / 0.3079 | 0.2273 / 0.2273 | +0.0806 | +0.0806 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 22285 / 22285 | 21115 / 21115 | +1170 | +1170 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1903 / 1903 | 2178 / 2178 | -275 | -275 |
| cache_creation_input_tokens | 29300 / 29300 | 18240 / 18240 | +11060 | +11060 |
| cache_read_input_tokens | 177031 / 177031 | 189061 / 189061 | -12030 | -12030 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
