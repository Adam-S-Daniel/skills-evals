# Eval report: workflow-path-audit

- Timestamp: 20261213T150708Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T150603Z-806dc3; started 2026-12-13T15:07:08Z, ended 2026-12-13T15:07:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.39 to 0.39, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.35 over 2 call(s); agent $0.35, judge $0.00, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.04); Fable meter 0.00 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 10 of 12) | 0.1618 / 0.1618 |
| without_skill | 1 | 0 | 10/12 | skipped: the version with the skill passed more checks (12 of 12 vs 10 of 12) | 0.1871 / 0.1871 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1618 / 0.1618 | 0.1871 / 0.1871 | -0.0253 | -0.0253 |
| num_turns | 5 / 5 | 6 / 6 | -1 | -1 |
| duration_ms | 15185 / 15185 | 24887 / 24887 | -9702 | -9702 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 1500 / 1500 | 3037 / 3037 | -1537 | -1537 |
| cache_creation_input_tokens | 31876 / 31876 | 33201 / 33201 | -1325 | -1325 |
| cache_read_input_tokens | 193174 / 193174 | 239170 / 239170 | -45996 | -45996 |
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
