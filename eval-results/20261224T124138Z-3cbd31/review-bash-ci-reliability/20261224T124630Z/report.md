# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T124630Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124138Z-3cbd31; started 2026-12-24T12:46:30Z, ended 2026-12-24T12:48:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.84 over 4 call(s); agent $0.61, judge $0.23, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.61 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.6 (7.6 to 7.6, 1 judged) | 0.3644 / 0.3644 |
| without_skill | 1 | 0 | 7/7 | 8.2 (8.2 to 8.2, 1 judged) | 0.2450 / 0.2450 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3644 / 0.3644 | 0.2450 / 0.2450 | +0.1194 | +0.1194 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 36206 / 36206 | 34272 / 34272 | +1934 | +1934 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4195 / 4195 | 3970 / 3970 | +225 | +225 |
| cache_creation_input_tokens | 31632 / 31632 | 17132 / 17132 | +14500 | +14500 |
| cache_read_input_tokens | 137044 / 137044 | 142432 / 142432 | -5388 | -5388 |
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
