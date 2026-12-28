# Eval report: workflow-path-audit

- Timestamp: 20261228T224755Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T224635Z-6f2262; started 2026-12-28T22:47:55Z, ended 2026-12-28T22:50:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.52 over 2 call(s); agent $0.52, judge $0.00, guard $0.00; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.52 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.2645 / 0.2645 |
| without_skill | 1 | 0 | 11/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.2514 / 0.2514 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2645 / 0.2645 | 0.2514 / 0.2514 | +0.0131 | +0.0131 |
| num_turns | 9 / 9 | 8 / 8 | +1 | +1 |
| duration_ms | 51145 / 51145 | 79003 / 79003 | -27858 | -27858 |
| input_tokens | 16 / 16 | 16 / 16 | 0 | 0 |
| output_tokens | 6611 / 6611 | 10079 / 10079 | -3468 | -3468 |
| cache_creation_input_tokens | 42037 / 42037 | 28954 / 28954 | +13083 | +13083 |
| cache_read_input_tokens | 301775 / 301775 | 347736 / 347736 | -45961 | -45961 |
| tool_errors | 2 / 2 | 3 / 3 | -1 | -1 |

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
| project-files-unchanged | 1/1 | 0/1 |
