# Eval report: workflow-path-audit

- Timestamp: 20261224T071441Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T070946Z-eaf785; started 2026-12-24T07:14:41Z, ended 2026-12-24T07:18:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.45 over 4 call(s); agent $1.22, judge $0.23, guard $0.00; last agent call $0.75
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.11 to 0.12); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.22 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.0 (8.0 to 8.0, 1 judged) | 0.4680 / 0.4680 |
| without_skill | 1 | 0 | 12/12 | 7.4 (7.4 to 7.4, 1 judged) | 0.7500 / 0.7500 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4680 / 0.4680 | 0.7500 / 0.7500 | -0.2819 | -0.2819 |
| num_turns | 6 / 6 | 17 / 17 | -11 | -11 |
| duration_ms | 45498 / 45498 | 150714 / 150714 | -105216 | -105216 |
| input_tokens | 10 / 10 | 24 / 24 | -14 | -14 |
| output_tokens | 5295 / 5295 | 11941 / 11941 | -6646 | -6646 |
| cache_creation_input_tokens | 41544 / 41544 | 48879 / 48879 | -7335 | -7335 |
| cache_read_input_tokens | 148563 / 148563 | 600026 / 600026 | -451463 | -451463 |
| tool_errors | 1 / 1 | 5 / 5 | -4 | -4 |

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
