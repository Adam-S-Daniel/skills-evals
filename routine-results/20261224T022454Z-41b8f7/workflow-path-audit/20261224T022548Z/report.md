# Eval report: workflow-path-audit

- Timestamp: 20261224T022548Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T022454Z-41b8f7; started 2026-12-24T02:25:48Z, ended 2026-12-24T02:27:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.35 to 0.35, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.06 over 4 call(s); agent $0.85, judge $0.22, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.85 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.6216 / 0.6216 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.2238 / 0.2238 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6216 / 0.6216 | 0.2238 / 0.2238 | +0.3978 | +0.3978 |
| num_turns | 14 / 14 | 5 / 5 | +9 | +9 |
| duration_ms | 62775 / 62775 | 18751 / 18751 | +44024 | +44024 |
| input_tokens | 30 / 30 | 10 / 10 | +20 | +20 |
| output_tokens | 5604 / 5604 | 2044 / 2044 | +3560 | +3560 |
| cache_creation_input_tokens | 48437 / 48437 | 18137 / 18137 | +30300 | +30300 |
| cache_read_input_tokens | 609643 / 609643 | 189087 / 189087 | +420556 | +420556 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
