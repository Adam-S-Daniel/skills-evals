# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T082837Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T082537Z-27098f; started 2026-12-29T08:28:37Z, ended 2026-12-29T08:30:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.31, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.1774 / 0.1774 |
| without_skill | 1 | 0 | 7/7 | 8.9 (8.9 to 8.9, 1 judged) | 0.1371 / 0.1371 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1774 / 0.1774 | 0.1371 / 0.1371 | +0.0404 | +0.0404 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 29111 / 29111 | 35823 / 35823 | -6712 | -6712 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 4160 / 4160 | 4962 / 4962 | -802 | -802 |
| cache_creation_input_tokens | 30528 / 30528 | 17221 / 17221 | +13307 | +13307 |
| cache_read_input_tokens | 137087 / 137087 | 185328 / 185328 | -48241 | -48241 |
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
