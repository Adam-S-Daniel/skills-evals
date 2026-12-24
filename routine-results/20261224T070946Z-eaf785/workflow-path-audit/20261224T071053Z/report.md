# Eval report: workflow-path-audit

- Timestamp: 20261224T071053Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T070946Z-eaf785; started 2026-12-24T07:10:53Z, ended 2026-12-24T07:14:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.31 over 4 call(s); agent $1.07, judge $0.25, guard $0.00; last agent call $0.45
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.11); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.07 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.0 (8.0 to 8.0, 1 judged) | 0.6207 / 0.6207 |
| without_skill | 1 | 0 | 12/12 | 7.8 (7.8 to 7.8, 1 judged) | 0.4453 / 0.4453 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6207 / 0.6207 | 0.4453 / 0.4453 | +0.1753 | +0.1753 |
| num_turns | 11 / 11 | 7 / 7 | +4 | +4 |
| duration_ms | 86955 / 86955 | 99050 / 99050 | -12095 | -12095 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 9167 / 9167 | 8414 / 8414 | +753 | +753 |
| cache_creation_input_tokens | 46588 / 46588 | 28319 / 28319 | +18269 | +18269 |
| cache_read_input_tokens | 322869 / 322869 | 252318 / 252318 | +70551 | +70551 |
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
| project-files-unchanged | 1/1 | 1/1 |
