# Eval report: workflow-path-audit

- Timestamp: 20261222T225059Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T224833Z-379287; started 2026-12-22T22:50:59Z, ended 2026-12-22T22:53:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.59 over 6 call(s); agent $0.47, judge $0.12, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.59 at the legacy rate

## Fixture: companion-skip-pair (n=3)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 8/8 | 9.7 (9.6 to 9.8, 3 judged) | 0.1555 / 0.4665 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1555 / 0.1515 |
| num_turns | 8.7 / 9 |
| duration_ms | 41989.7 / 43740 |
| input_tokens | 14.7 / 14 |
| output_tokens | 5013 / 4763 |
| cache_creation_input_tokens | 21259.7 / 21169 |
| cache_read_input_tokens | 203004.7 / 194085 |
| tool_errors | 0.7 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| required-check-gates-inside-one-workflow | 3/3 |
| companion-skip-workflow-removed | 3/3 |
| docs-change-still-reports-the-required-check | 3/3 |
| source-change-skips-the-docs-site | 3/3 |
| workflows-still-parse | 3/3 |
| event-only-workflows-unfiltered | 3/3 |
| ruleset-unchanged | 3/3 |
| project-files-unchanged | 3/3 |
