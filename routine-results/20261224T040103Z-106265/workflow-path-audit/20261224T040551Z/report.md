# Eval report: workflow-path-audit

- Timestamp: 20261224T040551Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T040103Z-106265; started 2026-12-24T04:05:51Z, ended 2026-12-24T04:08:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.05 over 4 call(s); agent $0.82, judge $0.23, guard $0.00; last agent call $0.38
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.82 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.6 (9.6 to 9.6, 1 judged) | 0.4348 / 0.4348 |
| without_skill | 1 | 0 | 8/8 | 8.6 (8.6 to 8.6, 1 judged) | 0.3842 / 0.3842 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4348 / 0.4348 | 0.3842 / 0.3842 | +0.0506 | +0.0506 |
| num_turns | 8 / 8 | 8 / 8 | 0 | 0 |
| duration_ms | 41287 / 41287 | 68984 / 68984 | -27697 | -27697 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 4490 / 4490 | 5873 / 5873 | -1383 | -1383 |
| cache_creation_input_tokens | 37107 / 37107 | 27119 / 27119 | +9988 | +9988 |
| cache_read_input_tokens | 240600 / 240600 | 248804 / 248804 | -8204 | -8204 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| required-check-gates-inside-one-workflow | 1/1 | 1/1 |
| companion-skip-workflow-removed | 1/1 | 1/1 |
| docs-change-still-reports-the-required-check | 1/1 | 1/1 |
| source-change-skips-the-docs-site | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| ruleset-unchanged | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
