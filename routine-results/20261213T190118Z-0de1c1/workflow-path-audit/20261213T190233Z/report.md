# Eval report: workflow-path-audit

- Timestamp: 20261213T190233Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T190118Z-0de1c1; started 2026-12-13T19:02:33Z, ended 2026-12-13T19:05:43Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.41 over 2 call(s); agent $1.41, judge $0.00, guard $0.00; last agent call $0.94
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.11); Fable meter 0.00 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5, claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.4696 / 0.4696 |
| without_skill | 1 | 0 | 11/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.9440 / 0.9440 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4696 / 0.4696 | 0.9440 / 0.9440 | -0.4744 | -0.4744 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 31187 / 31187 | 148591 / 148591 | -117404 | -117404 |
| input_tokens | 16 / 16 | 16 / 16 | 0 | 0 |
| output_tokens | 3065 / 3065 | 11945 / 11945 | -8880 | -8880 |
| cache_creation_input_tokens | 42839 / 42839 | 50811 / 50811 | -7972 | -7972 |
| cache_read_input_tokens | 327593 / 327593 | 336855 / 336855 | -9262 | -9262 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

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
