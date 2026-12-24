# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T101512Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T101401Z-cb4b02; started 2026-12-24T10:15:12Z, ended 2026-12-24T10:17:04Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.88 over 4 call(s); agent $0.64, judge $0.24, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.64 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.3640 / 0.3640 |
| without_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.2766 / 0.2766 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3640 / 0.3640 | 0.2766 / 0.2766 | +0.0873 | +0.0873 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 36971 / 36971 | 40750 / 40750 | -3779 | -3779 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 4174 / 4174 | 4686 / 4686 | -512 | -512 |
| cache_creation_input_tokens | 31671 / 31671 | 18239 / 18239 | +13432 | +13432 |
| cache_read_input_tokens | 135482 / 135482 | 184829 / 184829 | -49347 | -49347 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
