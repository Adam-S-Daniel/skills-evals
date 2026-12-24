# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T020138Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T020040Z-74bb11; started 2026-12-24T02:01:38Z, ended 2026-12-24T02:02:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.34, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.34 over 4 call(s); agent $0.28, judge $0.06, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.34 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 7.7 (7.7 to 7.7, 1 judged) | 0.1491 / 0.1491 |
| without_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1311 / 0.1311 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1491 / 0.1491 | 0.1311 / 0.1311 | +0.0180 | +0.0180 |
| num_turns | 8 / 8 | 4 / 4 | +4 | +4 |
| duration_ms | 17695 / 17695 | 9294 / 9294 | +8401 | +8401 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 1736 / 1736 | 1121 / 1121 | +615 | +615 |
| cache_creation_input_tokens | 27362 / 27362 | 26535 / 26535 | +827 | +827 |
| cache_read_input_tokens | 222891 / 222891 | 137775 / 137775 | +85116 | +85116 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
