# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T050147Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T045751Z-5c2028; started 2026-12-24T05:01:47Z, ended 2026-12-24T05:02:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.42 to 0.42, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.34 over 4 call(s); agent $0.29, judge $0.06, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.34 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 7.7 (7.7 to 7.7, 1 judged) | 0.1349 / 0.1349 |
| without_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1509 / 0.1509 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1349 / 0.1349 | 0.1509 / 0.1509 | -0.0160 | -0.0160 |
| num_turns | 4 / 4 | 8 / 8 | -4 | -4 |
| duration_ms | 13213 / 13213 | 16542 / 16542 | -3329 | -3329 |
| input_tokens | 8 / 8 | 12 / 12 | -4 | -4 |
| output_tokens | 1416 / 1416 | 1699 / 1699 | -283 | -283 |
| cache_creation_input_tokens | 26728 / 26728 | 27846 / 27846 | -1118 | -1118 |
| cache_read_input_tokens | 137972 / 137972 | 224925 / 224925 | -86953 | -86953 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
