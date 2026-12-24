# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T050333Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T045751Z-5c2028; started 2026-12-24T05:03:33Z, ended 2026-12-24T05:04:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.42 to 0.42, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 4 call(s); agent $0.28, judge $0.05, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1393 / 0.1393 |
| without_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1370 / 0.1370 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1393 / 0.1393 | 0.1370 / 0.1370 | +0.0023 | +0.0023 |
| num_turns | 4 / 4 | 4 / 4 | 0 | 0 |
| duration_ms | 15739 / 15739 | 13823 / 13823 | +1916 | +1916 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 1642 / 1642 | 1479 / 1479 | +163 | +163 |
| cache_creation_input_tokens | 27250 / 27250 | 27097 / 27097 | +153 | +153 |
| cache_read_input_tokens | 138682 / 138682 | 138262 / 138262 | +420 | +420 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
