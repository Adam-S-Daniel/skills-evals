# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T041750Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T041303Z-55e509; started 2026-12-24T04:17:50Z, ended 2026-12-24T04:18:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.78 over 4 call(s); agent $0.65, judge $0.13, guard $0.00; last agent call $0.32
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.65 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.3289 / 0.3289 |
| without_skill | 1 | 0 | 3/3 | 7.5 (7.5 to 7.5, 1 judged) | 0.3241 / 0.3241 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3289 / 0.3289 | 0.3241 / 0.3241 | +0.0047 | +0.0047 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 14315 / 14315 | 17033 / 17033 | -2718 | -2718 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1463 / 1463 | 1299 / 1299 | +164 | +164 |
| cache_creation_input_tokens | 33694 / 33694 | 33518 / 33518 | +176 | +176 |
| cache_read_input_tokens | 149990 / 149990 | 149775 / 149775 | +215 | +215 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
