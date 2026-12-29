# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T073509Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T073402Z-ddedee; started 2026-12-29T07:35:09Z, ended 2026-12-29T07:37:02Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.88 over 4 call(s); agent $0.65, judge $0.23, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.65 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.6 (7.6 to 7.6, 1 judged) | 0.3596 / 0.3596 |
| without_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.2856 / 0.2856 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3596 / 0.3596 | 0.2856 / 0.2856 | +0.0740 | +0.0740 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 37079 / 37079 | 46313 / 46313 | -9234 | -9234 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 4040 / 4040 | 4875 / 4875 | -835 | -835 |
| cache_creation_input_tokens | 31409 / 31409 | 18817 / 18817 | +12592 | +12592 |
| cache_read_input_tokens | 137431 / 137431 | 187395 / 187395 | -49964 | -49964 |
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
