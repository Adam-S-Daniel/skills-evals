# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T033509Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T033044Z-42cace; started 2026-12-24T03:35:09Z, ended 2026-12-24T03:36:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.38 to 0.38, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.78 over 4 call(s); agent $0.64, judge $0.14, guard $0.00; last agent call $0.32
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.64 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.5 (8.5 to 8.5, 1 judged) | 0.3215 / 0.3215 |
| without_skill | 1 | 0 | 3/3 | 8.5 (8.5 to 8.5, 1 judged) | 0.3201 / 0.3201 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3215 / 0.3215 | 0.3201 / 0.3201 | +0.0014 | +0.0014 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 12328 / 12328 | 12274 / 12274 | +54 | +54 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1260 / 1260 | 1232 / 1232 | +28 | +28 |
| cache_creation_input_tokens | 33273 / 33273 | 33189 / 33189 | +84 | +84 |
| cache_read_input_tokens | 150156 / 150156 | 149525 / 149525 | +631 | +631 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
