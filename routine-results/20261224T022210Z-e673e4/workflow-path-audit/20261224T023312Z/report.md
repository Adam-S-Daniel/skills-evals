# Eval report: workflow-path-audit

- Timestamp: 20261224T023312Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T022210Z-e673e4; started 2026-12-24T02:33:12Z, ended 2026-12-24T02:36:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.35 to 0.36, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.29 over 4 call(s); agent $1.06, judge $0.23, guard $0.00; last agent call $0.47
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.06 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.2 (8.2 to 8.2, 1 judged) | 0.5916 / 0.5916 |
| without_skill | 1 | 0 | 12/12 | 7.2 (7.2 to 7.2, 1 judged) | 0.4706 / 0.4706 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5916 / 0.5916 | 0.4706 / 0.4706 | +0.1210 | +0.1210 |
| num_turns | 10 / 10 | 7 / 7 | +3 | +3 |
| duration_ms | 86131 / 86131 | 89479 / 89479 | -3348 | -3348 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 8351 / 8351 | 9213 / 9213 | -862 | -862 |
| cache_creation_input_tokens | 45089 / 45089 | 29610 / 29610 | +15479 | +15479 |
| cache_read_input_tokens | 319039 / 319039 | 247244 / 247244 | +71795 | +71795 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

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
