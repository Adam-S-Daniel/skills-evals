# Eval report: workflow-path-audit

- Timestamp: 20261222T224910Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T224833Z-379287; started 2026-12-22T22:49:10Z, ended 2026-12-22T22:50:58Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.78 over 6 call(s); agent $0.59, judge $0.19, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.02 points; 3 role total(s) without token counts priced from $0.59 at the legacy rate

## Fixture: companion-skip-pair (n=3)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5.7/8 | 3.6 (2.2 to 6.2, 3 judged) | 0.1955 / 0.5864 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1955 / 0.1782 |
| num_turns | 4.3 / 4 |
| duration_ms | 26349.3 / 24386 |
| input_tokens | 8.7 / 8 |
| output_tokens | 2387 / 2278 |
| cache_creation_input_tokens | 15756 / 15723 |
| cache_read_input_tokens | 108277.7 / 96844 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| required-check-gates-inside-one-workflow | 0/3 |
| companion-skip-workflow-removed | 1/3 |
| docs-change-still-reports-the-required-check | 1/3 |
| source-change-skips-the-docs-site | 3/3 |
| workflows-still-parse | 3/3 |
| event-only-workflows-unfiltered | 3/3 |
| ruleset-unchanged | 3/3 |
| project-files-unchanged | 3/3 |
