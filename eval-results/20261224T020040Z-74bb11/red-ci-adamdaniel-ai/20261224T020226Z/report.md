# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T020226Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T020040Z-74bb11; started 2026-12-24T02:02:26Z, ended 2026-12-24T02:03:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 4 call(s); agent $0.27, judge $0.06, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1369 / 0.1369 |
| without_skill | 1 | 0 | 3/3 | 7.7 (7.7 to 7.7, 1 judged) | 0.1330 / 0.1330 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1369 / 0.1369 | 0.1330 / 0.1330 | +0.0039 | +0.0039 |
| num_turns | 4 / 4 | 4 / 4 | 0 | 0 |
| duration_ms | 12641 / 12641 | 10961 / 10961 | +1680 | +1680 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 1592 / 1592 | 1324 / 1324 | +268 | +268 |
| cache_creation_input_tokens | 26789 / 26789 | 26498 / 26498 | +291 | +291 |
| cache_read_input_tokens | 138301 / 138301 | 137548 / 137548 | +753 | +753 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
