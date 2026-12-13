# Eval report: workflow-path-audit

- Timestamp: 20261213T194744Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T194622Z-5af39b; started 2026-12-13T19:47:44Z, ended 2026-12-13T19:50:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.51, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.21 over 2 call(s); agent $1.21, judge $0.00, guard $0.00; last agent call $0.66
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.09); Fable meter 0.00 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 7 of 12) | 0.5506 / 0.5506 |
| without_skill | 1 | 0 | 7/12 | skipped: the version with the skill passed more checks (12 of 12 vs 7 of 12) | 0.6636 / 0.6636 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5506 / 0.5506 | 0.6636 / 0.6636 | -0.1130 | -0.1130 |
| num_turns | 10 / 10 | 7 / 7 | +3 | +3 |
| duration_ms | 59983 / 59983 | 114451 / 114451 | -54468 | -54468 |
| input_tokens | 22 / 22 | 18 / 18 | +4 | +4 |
| output_tokens | 4374 / 4374 | 9034 / 9034 | -4660 | -4660 |
| cache_creation_input_tokens | 45423 / 45423 | 50730 / 50730 | -5307 | -5307 |
| cache_read_input_tokens | 442531 / 442531 | 325122 / 325122 | +117409 | +117409 |
| tool_errors | 1 / 1 | 4 / 4 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 1/1 | 0/1 |
| compiler-config-builds | 1/1 | 0/1 |
| node-version-file-builds | 1/1 | 0/1 |
| own-workflow-edit-builds | 1/1 | 0/1 |
| docs-only-reports-and-skips | 1/1 | 1/1 |
| source-change-builds | 1/1 | 1/1 |
| required-check-gates-inside | 1/1 | 1/1 |
| source-change-skips-docs | 1/1 | 0/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
