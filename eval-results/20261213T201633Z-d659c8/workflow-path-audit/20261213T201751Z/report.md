# Eval report: workflow-path-audit

- Timestamp: 20261213T201751Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T201633Z-d659c8; started 2026-12-13T20:17:51Z, ended 2026-12-13T20:21:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.36 over 2 call(s); agent $1.36, judge $0.00, guard $0.00; last agent call $0.87
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.00 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.4909 / 0.4909 |
| without_skill | 1 | 0 | 11/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.8737 / 0.8737 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4909 / 0.4909 | 0.8737 / 0.8737 | -0.3828 | -0.3828 |
| num_turns | 8 / 8 | 18 / 18 | -10 | -10 |
| duration_ms | 46789 / 46789 | 157717 / 157717 | -110928 | -110928 |
| input_tokens | 16 / 16 | 30 / 30 | -14 | -14 |
| output_tokens | 3713 / 3713 | 14415 / 14415 | -10702 | -10702 |
| cache_creation_input_tokens | 44113 / 44113 | 52435 / 52435 | -8322 | -8322 |
| cache_read_input_tokens | 276818 / 276818 | 829074 / 829074 | -552256 | -552256 |
| tool_errors | 0 / 0 | 3 / 3 | -3 | -3 |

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
