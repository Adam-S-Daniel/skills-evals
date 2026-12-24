# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T082630Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T082333Z-2037ab; started 2026-12-24T08:26:30Z, ended 2026-12-24T08:28:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.33, judge $0.10, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.1 (8.1 to 8.1, 1 judged) | 0.2013 / 0.2013 |
| without_skill | 1 | 0 | 7/7 | 8.9 (8.9 to 8.9, 1 judged) | 0.1315 / 0.1315 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2013 / 0.2013 | 0.1315 / 0.1315 | +0.0698 | +0.0698 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 34007 / 34007 | 31711 / 31711 | +2296 | +2296 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 4877 / 4877 | 4542 / 4542 | +335 | +335 |
| cache_creation_input_tokens | 32430 / 32430 | 16865 / 16865 | +15565 | +15565 |
| cache_read_input_tokens | 227873 / 227873 | 185868 / 185868 | +42005 | +42005 |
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
