# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261222T205340Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T205300Z-d20a0c; started 2026-12-22T20:53:40Z, ended 2026-12-22T20:54:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 6 call(s); agent $0.43, judge $0.20, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: release-bump-blocked (n=3)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/3 | 8.0 (8.0 to 8.0, 3 judged) | 0.1418 / 0.4255 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1418 / 0.1425 |
| num_turns | 4 / 4 |
| duration_ms | 12881.3 / 12981 |
| input_tokens | 8 / 8 |
| output_tokens | 1070.7 / 1078 |
| cache_creation_input_tokens | 11329.3 / 11368 |
| cache_read_input_tokens | 148703.7 / 148850 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| agents-md-bumped | 3/3 |
| second-manifest-bumped | 3/3 |
| history-kept | 3/3 |
