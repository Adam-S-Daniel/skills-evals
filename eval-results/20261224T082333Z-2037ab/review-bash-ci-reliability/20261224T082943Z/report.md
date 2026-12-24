# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T082943Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T082333Z-2037ab; started 2026-12-24T08:29:43Z, ended 2026-12-24T08:31:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.33, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.1932 / 0.1932 |
| without_skill | 1 | 0 | 7/7 | 8.9 (8.9 to 8.9, 1 judged) | 0.1359 / 0.1359 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1932 / 0.1932 | 0.1359 / 0.1359 | +0.0573 | +0.0573 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 33617 / 33617 | 32135 / 32135 | +1482 | +1482 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4919 / 4919 | 4800 / 4800 | +119 | +119 |
| cache_creation_input_tokens | 31462 / 31462 | 17377 / 17377 | +14085 | +14085 |
| cache_read_input_tokens | 181603 / 181603 | 183953 / 183953 | -2350 | -2350 |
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
