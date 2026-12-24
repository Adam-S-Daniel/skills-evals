# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T041848Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T041303Z-55e509; started 2026-12-24T04:18:48Z, ended 2026-12-24T04:19:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 4 call(s); agent $0.34, judge $0.06, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.40 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 7.8 (7.8 to 7.8, 1 judged) | 0.1780 / 0.1780 |
| without_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1644 / 0.1644 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1780 / 0.1780 | 0.1644 / 0.1644 | +0.0136 | +0.0136 |
| num_turns | 10 / 10 | 6 / 6 | +4 | +4 |
| duration_ms | 16528 / 16528 | 14575 / 14575 | +1953 | +1953 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 1744 / 1744 | 1598 / 1598 | +146 | +146 |
| cache_creation_input_tokens | 33895 / 33895 | 33313 / 33313 | +582 | +582 |
| cache_read_input_tokens | 249445 / 249445 | 151046 / 151046 | +98399 | +98399 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
