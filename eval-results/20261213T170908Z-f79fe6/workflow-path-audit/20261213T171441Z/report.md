# Eval report: workflow-path-audit

- Timestamp: 20261213T171441Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T170908Z-f79fe6; started 2026-12-13T17:14:41Z, ended 2026-12-13T17:15:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 4 call(s); agent $0.34, judge $0.08, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.0 (8.0 to 8.0, 1 judged) | 0.1764 / 0.1764 |
| without_skill | 1 | 0 | 12/12 | 8.0 (8.0 to 8.0, 1 judged) | 0.1624 / 0.1624 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1764 / 0.1764 | 0.1624 / 0.1624 | +0.0140 | +0.0140 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 19911 / 19911 | 16834 / 16834 | +3077 | +3077 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 2100 / 2100 | 1571 / 1571 | +529 | +529 |
| cache_creation_input_tokens | 32839 / 32839 | 31872 / 31872 | +967 | +967 |
| cache_read_input_tokens | 239723 / 239723 | 191780 / 191780 | +47943 | +47943 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 1/1 | 1/1 |
| compiler-config-builds | 1/1 | 1/1 |
| node-version-file-builds | 1/1 | 1/1 |
| own-workflow-edit-builds | 1/1 | 1/1 |
| docs-only-reports-and-skips | 1/1 | 1/1 |
| source-change-builds | 1/1 | 1/1 |
| required-check-gates-inside | 1/1 | 1/1 |
| source-change-skips-docs | 1/1 | 1/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
