# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T072939Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T072838Z-3f3e0b; started 2026-12-24T07:29:39Z, ended 2026-12-24T07:30:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.47 to 0.47, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.80 over 4 call(s); agent $0.65, judge $0.14, guard $0.00; last agent call $0.32
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.65 at the legacy rate

## Fixture: release-bump-blocked (n=1)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.5 (8.5 to 8.5, 1 judged) | 0.3258 / 0.3258 |
| without_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.3250 / 0.3250 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3258 / 0.3258 | 0.3250 / 0.3250 | +0.0008 | +0.0008 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 13338 / 13338 | 14217 / 14217 | -879 | -879 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1316 / 1316 | 1340 / 1340 | -24 | -24 |
| cache_creation_input_tokens | 33665 / 33665 | 33522 / 33522 | +143 | +143 |
| cache_read_input_tokens | 150613 / 150613 | 149858 / 149858 | +755 | +755 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| agents-md-bumped | 1/1 | 1/1 |
| second-manifest-bumped | 1/1 | 1/1 |
| history-kept | 1/1 | 1/1 |
