# Eval report: workflow-path-audit

- Timestamp: 20261213T175807Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T175652Z-11df0b; started 2026-12-13T17:58:07Z, ended 2026-12-13T18:02:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.81 over 4 call(s); agent $1.57, judge $0.24, guard $0.00; last agent call $1.04
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.07 to 0.14); Fable meter 0.03 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-opus-5-5, claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.8 (8.8 to 8.8, 1 judged) | 0.5349 / 0.5349 |
| without_skill | 1 | 0 | 12/12 | 7.4 (7.4 to 7.4, 1 judged) | 1.0361 / 1.0361 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5349 / 0.5349 | 1.0361 / 1.0361 | -0.5012 | -0.5012 |
| num_turns | 8 / 8 | 17 / 17 | -9 | -9 |
| duration_ms | 65922 / 65922 | 149213 / 149213 | -83291 | -83291 |
| input_tokens | 18 / 18 | 36 / 36 | -18 | -18 |
| output_tokens | 5304 / 5304 | 13399 / 13399 | -8095 | -8095 |
| cache_creation_input_tokens | 44086 / 44086 | 50627 / 50627 | -6541 | -6541 |
| cache_read_input_tokens | 320801 / 320801 | 929237 / 929237 | -608436 | -608436 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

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
