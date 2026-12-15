# Eval report: workflow-path-audit

- Timestamp: 20261215T215954Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261215T215918Z-7a3a39; started 2026-12-15T21:59:54Z, ended 2026-12-15T22:02:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.61 over 6 call(s); agent $0.61, judge $0.00, guard $0.00; last agent call $0.07
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.06); Fable meter 0.00 points

## Fixture: required-gate-salience (n=3)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.348 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 3 | 0 | 12/12 | skipped: the version with the skill passed more checks (36 of 36 vs 32 of 36) | 0.1005 / 0.3014 |
| without_skill | 3 | 0 | 10.7/12 | skipped: the version with the skill passed more checks (36 of 36 vs 32 of 36) | 0.1019 / 0.3057 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1005 / 0.0615 | 0.1019 / 0.0679 | -0.0015 | -0.0064 |
| num_turns | 6 / 6 | 5.3 / 5 | +0.7 | +1 |
| duration_ms | 20347 / 19545 | 21096 / 21535 | -749 | -1990 |
| input_tokens | 12 / 12 | 10.7 / 10 | +1.3 | +2 |
| output_tokens | 2027 / 1888 | 2433 / 2702 | -406 | -814 |
| cache_creation_input_tokens | 13552 / 3972 | 13705 / 4317 | -153 | -345 |
| cache_read_input_tokens | 259585 / 268445 | 227398.7 / 221542 | +32186.3 | +46903 |
| tool_errors | 0.7 / 1 | 0.3 / 0 | +0.3 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 3/3 | 3/3 |
| compiler-config-builds | 3/3 | 3/3 |
| node-version-file-builds | 3/3 | 3/3 |
| own-workflow-edit-builds | 3/3 | 3/3 |
| docs-only-reports-and-skips | 3/3 | 3/3 |
| source-change-builds | 3/3 | 3/3 |
| required-check-gates-inside | 3/3 | 3/3 |
| source-change-skips-docs | 3/3 | 1/3 |
| docs-change-builds-docs | 3/3 | 3/3 |
| workflows-still-parse | 3/3 | 3/3 |
| event-only-workflows-unfiltered | 3/3 | 3/3 |
| project-files-unchanged | 3/3 | 1/3 |
