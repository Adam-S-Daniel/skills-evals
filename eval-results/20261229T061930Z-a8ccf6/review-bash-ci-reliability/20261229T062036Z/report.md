# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T062036Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T061930Z-a8ccf6; started 2026-12-29T06:20:36Z, ended 2026-12-29T06:22:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.33, judge $0.10, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.2 (8.2 to 8.2, 1 judged) | 0.2018 / 0.2018 |
| without_skill | 1 | 0 | 7/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.1322 / 0.1322 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2018 / 0.2018 | 0.1322 / 0.1322 | +0.0696 | +0.0696 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 45119 / 45119 | 33129 / 33129 | +11990 | +11990 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 5475 / 5475 | 4391 / 4391 | +1084 | +1084 |
| cache_creation_input_tokens | 32180 / 32180 | 17410 / 17410 | +14770 | +14770 |
| cache_read_input_tokens | 182782 / 182782 | 186473 / 186473 | -3691 | -3691 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
