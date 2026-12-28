# Eval report: workflow-path-audit

- Timestamp: 20261228T214017Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T213904Z-ce9bce; started 2026-12-28T21:40:17Z, ended 2026-12-28T21:42:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.03 to 0.03, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 2 call(s); agent $0.47, judge $0.00, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.2744 / 0.2744 |
| without_skill | 1 | 0 | 11/12 | skipped: the version with the skill passed more checks (12 of 12 vs 11 of 12) | 0.1986 / 0.1986 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2744 / 0.2744 | 0.1986 / 0.1986 | +0.0758 | +0.0758 |
| num_turns | 10 / 10 | 7 / 7 | +3 | +3 |
| duration_ms | 55111 / 55111 | 58334 / 58334 | -3223 | -3223 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 6780 / 6780 | 7100 / 7100 | -320 | -320 |
| cache_creation_input_tokens | 43719 / 43719 | 24770 / 24770 | +18949 | +18949 |
| cache_read_input_tokens | 317109 / 317109 | 285357 / 285357 | +31752 | +31752 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 1/1 | 1/1 |
| compiler-config-builds | 1/1 | 1/1 |
| node-version-file-builds | 1/1 | 1/1 |
| own-workflow-edit-builds | 1/1 | 1/1 |
| docs-only-reports-and-skips | 1/1 | 1/1 |
| source-change-builds | 1/1 | 1/1 |
| required-check-gates-inside | 1/1 | 0/1 |
| source-change-skips-docs | 1/1 | 1/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
