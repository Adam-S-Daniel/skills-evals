# Eval report: workflow-path-audit

- Timestamp: 20261222T233706Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T233619Z-913089; started 2026-12-22T23:37:06Z, ended 2026-12-22T23:45:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.39 over 6 call(s); agent $1.09, judge $0.30, guard $0.00; last agent call $0.45
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.11 to 0.11); Fable meter 0.04 points; 3 role total(s) without token counts priced from $1.09 at the legacy rate

## Fixture: required-gate-salience (n=3)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 11.7/12 | 8.0 (7.8 to 8.2, 3 judged) | 0.3641 / 1.0924 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.3641 / 0.3373 |
| num_turns | 8.7 / 8 |
| duration_ms | 155306 / 137861 |
| input_tokens | 14 / 12 |
| output_tokens | 6277 / 5745 |
| cache_creation_input_tokens | 24478 / 23459 |
| cache_read_input_tokens | 213604.3 / 173304 |
| tool_errors | 3 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| lockfile-bump-builds | 3/3 |
| compiler-config-builds | 3/3 |
| node-version-file-builds | 3/3 |
| own-workflow-edit-builds | 3/3 |
| docs-only-reports-and-skips | 2/3 |
| source-change-builds | 3/3 |
| required-check-gates-inside | 3/3 |
| source-change-skips-docs | 3/3 |
| docs-change-builds-docs | 3/3 |
| workflows-still-parse | 3/3 |
| event-only-workflows-unfiltered | 3/3 |
| project-files-unchanged | 3/3 |
