# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261223T133701Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T133617Z-8d844d; started 2026-12-23T13:37:01Z, ended 2026-12-23T13:37:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.27, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.36 over 4 call(s); agent $0.31, judge $0.05, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.36 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 7.7 (7.7 to 7.7, 1 judged) | 0.1631 / 0.1631 |
| without_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1468 / 0.1468 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1631 / 0.1631 | 0.1468 / 0.1468 | +0.0162 | +0.0162 |
| num_turns | 6 / 6 | 8 / 8 | -2 | -2 |
| duration_ms | 14403 / 14403 | 15365 / 15365 | -962 | -962 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 1405 / 1405 | 1644 / 1644 | -239 | -239 |
| cache_creation_input_tokens | 33457 / 33457 | 27049 / 27049 | +6408 | +6408 |
| cache_read_input_tokens | 151607 / 151607 | 221668 / 221668 | -70061 | -70061 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
