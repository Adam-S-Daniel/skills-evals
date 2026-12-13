# Eval report: workflow-path-audit

- Timestamp: 20261213T160629Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T160520Z-04ddc6; started 2026-12-13T16:06:29Z, ended 2026-12-13T16:10:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.69 over 2 call(s); agent $1.69, judge $0.00, guard $0.00; last agent call $1.07
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.06 to 0.13); Fable meter 0.00 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-opus-5-5, claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 10 of 12) | 0.6234 / 0.6234 |
| without_skill | 1 | 0 | 10/12 | skipped: the version with the skill passed more checks (12 of 12 vs 10 of 12) | 1.0662 / 1.0662 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6234 / 0.6234 | 1.0662 / 1.0662 | -0.4428 | -0.4428 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 52779 / 52779 | 170436 / 170436 | -117657 | -117657 |
| input_tokens | 18 / 18 | 16 / 16 | +2 | +2 |
| output_tokens | 4236 / 4236 | 14558 / 14558 | -10322 | -10322 |
| cache_creation_input_tokens | 58303 / 58303 | 55064 / 55064 | +3239 | +3239 |
| cache_read_input_tokens | 307712 / 307712 | 342377 / 342377 | -34665 | -34665 |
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
| source-change-skips-docs | 1/1 | 0/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 0/1 |
