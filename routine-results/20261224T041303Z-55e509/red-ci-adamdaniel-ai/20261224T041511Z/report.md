# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T041511Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T041303Z-55e509; started 2026-12-24T04:15:11Z, ended 2026-12-24T04:15:58Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.34 over 4 call(s); agent $0.28, judge $0.06, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.34 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1324 / 0.1324 |
| without_skill | 1 | 0 | 3/3 | 7.7 (7.7 to 7.7, 1 judged) | 0.1462 / 0.1462 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1324 / 0.1324 | 0.1462 / 0.1462 | -0.0138 | -0.0138 |
| num_turns | 4 / 4 | 8 / 8 | -4 | -4 |
| duration_ms | 12147 / 12147 | 14835 / 14835 | -2688 | -2688 |
| input_tokens | 8 / 8 | 12 / 12 | -4 | -4 |
| output_tokens | 1236 / 1236 | 1582 / 1582 | -346 | -346 |
| cache_creation_input_tokens | 26563 / 26563 | 27051 / 27051 | -488 | -488 |
| cache_read_input_tokens | 138003 / 138003 | 221393 / 221393 | -83390 | -83390 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
