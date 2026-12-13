# Eval report: workflow-path-audit

- Timestamp: 20261213T183457Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T183344Z-7c47de; started 2026-12-13T18:34:57Z, ended 2026-12-13T18:38:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.39 over 2 call(s); agent $1.39, judge $0.00, guard $0.00; last agent call $0.87
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.00 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5, claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/12 | skipped: the version with the skill passed more checks (11 of 12 vs 7 of 12) | 0.5229 / 0.5229 |
| without_skill | 1 | 0 | 7/12 | skipped: the version with the skill passed more checks (11 of 12 vs 7 of 12) | 0.8676 / 0.8676 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5229 / 0.5229 | 0.8676 / 0.8676 | -0.3446 | -0.3446 |
| num_turns | 9 / 9 | 8 / 8 | +1 | +1 |
| duration_ms | 50624 / 50624 | 122576 / 122576 | -71952 | -71952 |
| input_tokens | 16 / 16 | 18 / 18 | -2 | -2 |
| output_tokens | 5138 / 5138 | 9655 / 9655 | -4517 | -4517 |
| cache_creation_input_tokens | 44227 / 44227 | 51229 / 51229 | -7002 | -7002 |
| cache_read_input_tokens | 331543 / 331543 | 380862 / 380862 | -49319 | -49319 |
| tool_errors | 1 / 1 | 7 / 7 | -6 | -6 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 1/1 | 0/1 |
| compiler-config-builds | 1/1 | 0/1 |
| node-version-file-builds | 1/1 | 0/1 |
| own-workflow-edit-builds | 1/1 | 0/1 |
| docs-only-reports-and-skips | 1/1 | 1/1 |
| source-change-builds | 1/1 | 1/1 |
| required-check-gates-inside | 0/1 | 1/1 |
| source-change-skips-docs | 1/1 | 0/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
