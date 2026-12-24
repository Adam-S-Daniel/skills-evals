# Eval report: workflow-path-audit

- Timestamp: 20261224T022938Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T022454Z-41b8f7; started 2026-12-24T02:29:38Z, ended 2026-12-24T02:30:28Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.35 to 0.35, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.35 over 4 call(s); agent $0.26, judge $0.09, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.35 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.4 (8.4 to 8.4, 1 judged) | 0.1503 / 0.1503 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.1108 / 0.1108 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1503 / 0.1503 | 0.1108 / 0.1108 | +0.0394 | +0.0394 |
| num_turns | 4 / 4 | 6 / 6 | -2 | -2 |
| duration_ms | 16016 / 16016 | 14377 / 14377 | +1639 | +1639 |
| input_tokens | 8 / 8 | 12 / 12 | -4 | -4 |
| output_tokens | 2131 / 2131 | 1850 / 1850 | +281 | +281 |
| cache_creation_input_tokens | 28889 / 28889 | 17358 / 17358 | +11531 | +11531 |
| cache_read_input_tokens | 133853 / 133853 | 228762 / 228762 | -94909 | -94909 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
