# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T085346Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T085228Z-475674; started 2026-12-29T08:53:46Z, ended 2026-12-29T08:55:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.82 over 4 call(s); agent $0.60, judge $0.22, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.60 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.3535 / 0.3535 |
| without_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.2427 / 0.2427 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3535 / 0.3535 | 0.2427 / 0.2427 | +0.1108 | +0.1108 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 34240 / 34240 | 38442 / 38442 | -4202 | -4202 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 3830 / 3830 | 3960 / 3960 | -130 | -130 |
| cache_creation_input_tokens | 31179 / 31179 | 16893 / 16893 | +14286 | +14286 |
| cache_read_input_tokens | 137121 / 137121 | 141738 / 141738 | -4617 | -4617 |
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
