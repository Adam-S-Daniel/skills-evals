# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T102029Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T101401Z-cb4b02; started 2026-12-24T10:20:29Z, ended 2026-12-24T10:22:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.53, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.33, judge $0.10, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.1838 / 0.1838 |
| without_skill | 1 | 0 | 7/7 | 8.6 (8.6 to 8.6, 1 judged) | 0.1451 / 0.1451 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1838 / 0.1838 | 0.1451 / 0.1451 | +0.0387 | +0.0387 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 28540 / 28540 | 35648 / 35648 | -7108 | -7108 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 4331 / 4331 | 5106 / 5106 | -775 | -775 |
| cache_creation_input_tokens | 30620 / 30620 | 17823 / 17823 | +12797 | +12797 |
| cache_read_input_tokens | 180064 / 180064 | 227323 / 227323 | -47259 | -47259 |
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
