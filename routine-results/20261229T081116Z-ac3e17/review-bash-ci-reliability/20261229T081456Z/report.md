# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T081456Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T081116Z-ac3e17; started 2026-12-29T08:14:56Z, ended 2026-12-29T08:16:34Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.33, judge $0.10, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.1 (8.1 to 8.1, 1 judged) | 0.2031 / 0.2031 |
| without_skill | 1 | 0 | 7/7 | 8.7 (8.7 to 8.7, 1 judged) | 0.1310 / 0.1310 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2031 / 0.2031 | 0.1310 / 0.1310 | +0.0721 | +0.0721 |
| num_turns | 11 / 11 | 5 / 5 | +6 | +6 |
| duration_ms | 37630 / 37630 | 36935 / 36935 | +695 | +695 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 5119 / 5119 | 4465 / 4465 | +654 | +654 |
| cache_creation_input_tokens | 32267 / 32267 | 16975 / 16975 | +15292 | +15292 |
| cache_read_input_tokens | 227757 / 227757 | 184394 / 184394 | +43363 | +43363 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
