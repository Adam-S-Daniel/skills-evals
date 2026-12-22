# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T153552Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261222T153154Z-26e383; started 2026-12-22T15:35:52Z, ended 2026-12-22T15:37:23Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.17 to 0.17, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 4 call(s); agent $0.36, judge $0.10, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.1829 / 0.1829 |
| without_skill | 1 | 0 | 7/7 | 7.6 (7.6 to 7.6, 1 judged) | 0.1770 / 0.1770 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1829 / 0.1829 | 0.1770 / 0.1770 | +0.0058 | +0.0058 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 33326 / 33326 | 33457 / 33457 | -131 | -131 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4609 / 4609 | 4756 / 4756 | -147 | -147 |
| cache_creation_input_tokens | 29771 / 29771 | 28070 / 28070 | +1701 | +1701 |
| cache_read_input_tokens | 176712 / 176712 | 171744 / 171744 | +4968 | +4968 |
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
