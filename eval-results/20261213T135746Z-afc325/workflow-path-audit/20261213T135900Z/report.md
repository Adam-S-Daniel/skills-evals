# Eval report: workflow-path-audit

- Timestamp: 20261213T135900Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T135746Z-afc325; started 2026-12-13T13:59:00Z, ended 2026-12-13T14:00:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 4 call(s); agent $0.34, judge $0.07, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.04); Fable meter 0.00 points

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 9.0 (9.0 to 9.0, 1 judged) | 0.1703 / 0.1703 |
| without_skill | 1 | 0 | 12/12 | 9.0 (9.0 to 9.0, 1 judged) | 0.1705 / 0.1705 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1703 / 0.1703 | 0.1705 / 0.1705 | -0.0001 | -0.0001 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 17894 / 17894 | 20388 / 20388 | -2494 | -2494 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 1765 / 1765 | 1884 / 1884 | -119 | -119 |
| cache_creation_input_tokens | 32164 / 32164 | 31930 / 31930 | +234 | +234 |
| cache_read_input_tokens | 239891 / 239891 | 238706 / 238706 | +1185 | +1185 |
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
