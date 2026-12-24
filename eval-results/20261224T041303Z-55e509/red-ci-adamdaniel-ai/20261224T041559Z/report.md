# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T041559Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T041303Z-55e509; started 2026-12-24T04:15:59Z, ended 2026-12-24T04:16:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.80 over 4 call(s); agent $0.65, judge $0.14, guard $0.00; last agent call $0.32
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.65 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 9.0 (9.0 to 9.0, 1 judged) | 0.3310 / 0.3310 |
| without_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.3227 / 0.3227 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3310 / 0.3310 | 0.3227 / 0.3227 | +0.0083 | +0.0083 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 16359 / 16359 | 13565 / 13565 | +2794 | +2794 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1539 / 1539 | 1343 / 1343 | +196 | +196 |
| cache_creation_input_tokens | 33774 / 33774 | 33237 / 33237 | +537 | +537 |
| cache_read_input_tokens | 150161 / 150161 | 149571 / 149571 | +590 | +590 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
