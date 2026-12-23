# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261223T224422Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T224324Z-9c2d98; started 2026-12-23T22:44:22Z, ended 2026-12-23T22:45:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.31 to 0.31, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 4 call(s); agent $0.28, judge $0.05, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1460 / 0.1460 |
| without_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1331 / 0.1331 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1460 / 0.1460 | 0.1331 / 0.1331 | +0.0129 | +0.0129 |
| num_turns | 8 / 8 | 4 / 4 | +4 | +4 |
| duration_ms | 14451 / 14451 | 12942 / 12942 | +1509 | +1509 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 1542 / 1542 | 1271 / 1271 | +271 | +271 |
| cache_creation_input_tokens | 27100 / 27100 | 26657 / 26657 | +443 | +443 |
| cache_read_input_tokens | 222003 / 222003 | 137709 / 137709 | +84294 | +84294 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
