# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261222T205453Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T205300Z-d20a0c; started 2026-12-22T20:54:53Z, ended 2026-12-22T20:55:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.31 over 6 call(s); agent $0.22, judge $0.09, guard $0.00; last agent call $0.07
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.31 at the legacy rate

## Fixture: release-bump-blocked (n=3)

- Prompt: Release PR #41 is stuck BLOCKED: the required `pin-consistency` check is red after the version bump to 0.1.171. Fix the repository so the release is consistent and the check can pass.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/3 | 8.0 (7.7 to 8.3, 3 judged) | 0.0730 / 0.2189 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.0730 / 0.0731 |
| num_turns | 4.3 / 4 |
| duration_ms | 11344.7 / 11637 |
| input_tokens | 8 / 8 |
| output_tokens | 1258.3 / 1243 |
| cache_creation_input_tokens | 11339.3 / 11239 |
| cache_read_input_tokens | 150003.7 / 150089 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| agents-md-bumped | 3/3 |
| second-manifest-bumped | 3/3 |
| history-kept | 3/3 |
