# Eval report: workflow-path-audit

- Timestamp: 20261213T202125Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T201633Z-d659c8; started 2026-12-13T20:21:25Z, ended 2026-12-13T20:22:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 4 call(s); agent $0.36, judge $0.10, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/12 | 5.2 (5.2 to 5.2, 1 judged) | 0.1751 / 0.1751 |
| without_skill | 1 | 0 | 10/12 | 5.0 (5.0 to 5.0, 1 judged) | 0.1829 / 0.1829 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1751 / 0.1751 | 0.1829 / 0.1829 | -0.0078 | -0.0078 |
| num_turns | 5 / 5 | 6 / 6 | -1 | -1 |
| duration_ms | 22648 / 22648 | 23903 / 23903 | -1255 | -1255 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 2584 / 2584 | 2764 / 2764 | -180 | -180 |
| cache_creation_input_tokens | 32477 / 32477 | 32841 / 32841 | -364 | -364 |
| cache_read_input_tokens | 193031 / 193031 | 238561 / 238561 | -45530 | -45530 |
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
| source-change-skips-docs | 0/1 | 0/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 0/1 | 0/1 |
