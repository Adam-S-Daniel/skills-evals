# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T102201Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T101401Z-cb4b02; started 2026-12-24T10:22:01Z, ended 2026-12-24T10:23:37Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.80 over 4 call(s); agent $0.58, judge $0.21, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.58 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.1 (8.1 to 8.1, 1 judged) | 0.3468 / 0.3468 |
| without_skill | 1 | 0 | 7/7 | 8.2 (8.2 to 8.2, 1 judged) | 0.2357 / 0.2357 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3468 / 0.3468 | 0.2357 / 0.2357 | +0.1110 | +0.1110 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 32647 / 32647 | 32409 / 32409 | +238 | +238 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 3755 / 3755 | 3725 / 3725 | +30 | +30 |
| cache_creation_input_tokens | 30551 / 30551 | 16572 / 16572 | +13979 | +13979 |
| cache_read_input_tokens | 136067 / 136067 | 143051 / 143051 | -6984 | -6984 |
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
