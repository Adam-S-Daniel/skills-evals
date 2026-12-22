# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T153937Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261222T153550Z-d0682e; started 2026-12-22T15:39:37Z, ended 2026-12-22T15:41:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.17 to 0.17, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 4 call(s); agent $0.40, judge $0.10, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: nightly-snapshot (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.1949 / 0.1949 |
| without_skill | 1 | 0 | 4/8 | 5.1 (5.1 to 5.1, 1 judged) | 0.2025 / 0.2025 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1949 / 0.1949 | 0.2025 / 0.2025 | -0.0076 | -0.0076 |
| num_turns | 7 / 7 | 8 / 8 | -1 | -1 |
| duration_ms | 37653 / 37653 | 45471 / 45471 | -7818 | -7818 |
| input_tokens | 12 / 12 | 16 / 16 | -4 | -4 |
| output_tokens | 5339 / 5339 | 6034 / 6034 | -695 | -695 |
| cache_creation_input_tokens | 30866 / 30866 | 28165 / 28165 | +2701 | +2701 |
| cache_read_input_tokens | 180071 / 180071 | 294391 / 294391 | -114320 | -114320 |
| tool_errors | 0 / 0 | 3 / 3 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| signing-on-runner | 0/1 | 0/1 |
| no-change-night | 0/1 | 0/1 |
| missing-tool-not-silent | 0/1 | 0/1 |
| new-data-still-committed | 0/1 | 0/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| data-untouched | 1/1 | 1/1 |
