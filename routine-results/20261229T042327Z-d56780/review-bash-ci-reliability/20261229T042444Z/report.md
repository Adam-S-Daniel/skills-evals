# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T042444Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T042327Z-d56780; started 2026-12-29T04:24:44Z, ended 2026-12-29T04:26:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.06 to 0.07, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.34, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.1983 / 0.1983 |
| without_skill | 1 | 0 | 7/7 | 8.1 (8.1 to 8.1, 1 judged) | 0.1414 / 0.1414 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1983 / 0.1983 | 0.1414 / 0.1414 | +0.0569 | +0.0569 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 34722 / 34722 | 37766 / 37766 | -3044 | -3044 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 4764 / 4764 | 4968 / 4968 | -204 | -204 |
| cache_creation_input_tokens | 32017 / 32017 | 17245 / 17245 | +14772 | +14772 |
| cache_read_input_tokens | 225882 / 225882 | 227412 / 227412 | -1530 | -1530 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
