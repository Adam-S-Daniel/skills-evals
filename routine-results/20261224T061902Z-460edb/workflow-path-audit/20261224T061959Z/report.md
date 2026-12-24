# Eval report: workflow-path-audit

- Timestamp: 20261224T061959Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T061902Z-460edb; started 2026-12-24T06:19:59Z, ended 2026-12-24T06:23:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.44 to 0.44, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.18 over 4 call(s); agent $0.94, judge $0.24, guard $0.00; last agent call $0.43
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.94 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.0 (8.0 to 8.0, 1 judged) | 0.5099 / 0.5099 |
| without_skill | 1 | 0 | 12/12 | 7.4 (7.4 to 7.4, 1 judged) | 0.4295 / 0.4295 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5099 / 0.5099 | 0.4295 / 0.4295 | +0.0804 | +0.0804 |
| num_turns | 8 / 8 | 9 / 9 | -1 | -1 |
| duration_ms | 68940 / 68940 | 89731 / 89731 | -20791 | -20791 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 5794 / 5794 | 7422 / 7422 | -1628 | -1628 |
| cache_creation_input_tokens | 42710 / 42710 | 27576 / 27576 | +15134 | +15134 |
| cache_read_input_tokens | 261420 / 261420 | 302049 / 302049 | -40629 | -40629 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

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
