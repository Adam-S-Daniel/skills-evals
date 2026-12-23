# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261223T153846Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T153752Z-aee5dd; started 2026-12-23T15:38:46Z, ended 2026-12-23T15:39:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.35 over 4 call(s); agent $0.30, judge $0.05, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.35 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1498 / 0.1498 |
| without_skill | 1 | 0 | 3/3 | 7.3 (7.3 to 7.3, 1 judged) | 0.1469 / 0.1469 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1498 / 0.1498 | 0.1469 / 0.1469 | +0.0029 | +0.0029 |
| num_turns | 8 / 8 | 8 / 8 | 0 | 0 |
| duration_ms | 19243 / 19243 | 15849 / 15849 | +3394 | +3394 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 1808 / 1808 | 1639 / 1639 | +169 | +169 |
| cache_creation_input_tokens | 27360 / 27360 | 27083 / 27083 | +277 | +277 |
| cache_read_input_tokens | 222599 / 222599 | 221605 / 221605 | +994 | +994 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
