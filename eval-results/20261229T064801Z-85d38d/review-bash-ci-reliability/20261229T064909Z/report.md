# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T064909Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T064801Z-85d38d; started 2026-12-29T06:49:09Z, ended 2026-12-29T06:51:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.35, judge $0.10, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.1 (8.1 to 8.1, 1 judged) | 0.1861 / 0.1861 |
| without_skill | 1 | 0 | 7/7 | 8.9 (8.9 to 8.9, 1 judged) | 0.1659 / 0.1659 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1861 / 0.1861 | 0.1659 / 0.1659 | +0.0202 | +0.0202 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 36943 / 36943 | 48615 / 48615 | -11672 | -11672 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 4519 / 4519 | 5925 / 5925 | -1406 | -1406 |
| cache_creation_input_tokens | 30682 / 30682 | 19784 / 19784 | +10898 | +10898 |
| cache_read_input_tokens | 181196 / 181196 | 274594 / 274594 | -93398 | -93398 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
