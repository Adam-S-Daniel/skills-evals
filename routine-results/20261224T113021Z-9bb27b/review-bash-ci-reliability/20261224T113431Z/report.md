# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T113431Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T113021Z-9bb27b; started 2026-12-24T11:34:31Z, ended 2026-12-24T11:36:19Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.55, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.87 over 4 call(s); agent $0.64, judge $0.23, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.64 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.7 (7.7 to 7.7, 1 judged) | 0.3602 / 0.3602 |
| without_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.2798 / 0.2798 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3602 / 0.3602 | 0.2798 / 0.2798 | +0.0803 | +0.0803 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 35135 / 35135 | 42980 / 42980 | -7845 | -7845 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 4329 / 4329 | 4599 / 4599 | -270 | -270 |
| cache_creation_input_tokens | 30769 / 30769 | 18801 / 18801 | +11968 | +11968 |
| cache_read_input_tokens | 136936 / 136936 | 186916 / 186916 | -49980 | -49980 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
