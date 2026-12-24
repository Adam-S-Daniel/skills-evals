# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T033603Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T033044Z-42cace; started 2026-12-24T03:36:03Z, ended 2026-12-24T03:37:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.38 to 0.38, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.38 over 4 call(s); agent $0.32, judge $0.06, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.37 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 7.7 (7.7 to 7.7, 1 judged) | 0.1638 / 0.1638 |
| without_skill | 1 | 0 | 3/3 | 7.3 (7.3 to 7.3, 1 judged) | 0.1575 / 0.1575 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1638 / 0.1638 | 0.1575 / 0.1575 | +0.0063 | +0.0063 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 25012 / 25012 | 25441 / 25441 | -429 | -429 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 2186 / 2186 | 1941 / 1941 | +245 | +245 |
| cache_creation_input_tokens | 29253 / 29253 | 28264 / 28264 | +989 | +989 |
| cache_read_input_tokens | 183014 / 183014 | 181035 / 181035 | +1979 | +1979 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
