# Eval report: workflow-path-audit

- Timestamp: 20261228T210539Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T210424Z-122ebc; started 2026-12-28T21:05:39Z, ended 2026-12-28T21:08:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.02 to 0.02, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 4 call(s); agent $0.51, judge $0.12, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.63 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/12 | 6.8 (6.8 to 6.8, 1 judged) | 0.2780 / 0.2780 |
| without_skill | 1 | 0 | 11/12 | 6.8 (6.8 to 6.8, 1 judged) | 0.2346 / 0.2346 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2780 / 0.2780 | 0.2346 / 0.2346 | +0.0434 | +0.0434 |
| num_turns | 7 / 7 | 9 / 9 | -2 | -2 |
| duration_ms | 88554 / 88554 | 75952 / 75952 | +12602 | +12602 |
| input_tokens | 14 / 14 | 18 / 18 | -4 | -4 |
| output_tokens | 9667 / 9667 | 8583 / 8583 | +1084 | +1084 |
| cache_creation_input_tokens | 38242 / 38242 | 27362 / 27362 | +10880 | +10880 |
| cache_read_input_tokens | 283306 / 283306 | 392825 / 392825 | -109519 | -109519 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 1/1 | 1/1 |
| compiler-config-builds | 1/1 | 1/1 |
| node-version-file-builds | 1/1 | 1/1 |
| own-workflow-edit-builds | 1/1 | 1/1 |
| docs-only-reports-and-skips | 1/1 | 1/1 |
| source-change-builds | 1/1 | 1/1 |
| required-check-gates-inside | 1/1 | 0/1 |
| source-change-skips-docs | 1/1 | 1/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 0/1 | 1/1 |
