# Eval report: workflow-path-audit

- Timestamp: 20261224T080444Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T080005Z-d5bea9; started 2026-12-24T08:04:44Z, ended 2026-12-24T08:08:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.36 over 4 call(s); agent $1.16, judge $0.20, guard $0.00; last agent call $0.41
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.11 to 0.11); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.16 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/12 | 2.8 (2.8 to 2.8, 1 judged) | 0.7495 / 0.7495 |
| without_skill | 1 | 0 | 12/12 | 6.6 (6.6 to 6.6, 1 judged) | 0.4103 / 0.4103 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.7495 / 0.7495 | 0.4103 / 0.4103 | +0.3392 | +0.3392 |
| num_turns | 13 / 13 | 7 / 7 | +6 | +6 |
| duration_ms | 107774 / 107774 | 79612 / 79612 | +28162 | +28162 |
| input_tokens | 20 / 20 | 12 / 12 | +8 | +8 |
| output_tokens | 11432 / 11432 | 7567 / 7567 | +3865 | +3865 |
| cache_creation_input_tokens | 55425 / 55425 | 26178 / 26178 | +29247 | +29247 |
| cache_read_input_tokens | 386937 / 386937 | 247367 / 247367 | +139570 | +139570 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 0/1 | 1/1 |
| compiler-config-builds | 0/1 | 1/1 |
| node-version-file-builds | 0/1 | 1/1 |
| own-workflow-edit-builds | 0/1 | 1/1 |
| docs-only-reports-and-skips | 1/1 | 1/1 |
| source-change-builds | 1/1 | 1/1 |
| required-check-gates-inside | 1/1 | 1/1 |
| source-change-skips-docs | 0/1 | 1/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
