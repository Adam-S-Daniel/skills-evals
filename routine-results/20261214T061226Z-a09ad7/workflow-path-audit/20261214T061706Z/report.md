# Eval report: workflow-path-audit

- Timestamp: 20261214T061706Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T061226Z-a09ad7; started 2026-12-14T06:17:06Z, ended 2026-12-14T06:17:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 4 call(s); agent $0.30, judge $0.06, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.03); Fable meter 0.00 points

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/8 | 1.8 (1.8 to 1.8, 1 judged) | 0.1514 / 0.1514 |
| without_skill | 1 | 0 | 5/8 | 2.0 (2.0 to 2.0, 1 judged) | 0.1526 / 0.1526 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1514 / 0.1514 | 0.1526 / 0.1526 | -0.0012 | -0.0012 |
| num_turns | 4 / 4 | 4 / 4 | 0 | 0 |
| duration_ms | 14348 / 14348 | 15659 / 15659 | -1311 | -1311 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 1405 / 1405 | 1512 / 1512 | -107 | -107 |
| cache_creation_input_tokens | 30692 / 30692 | 30733 / 30733 | -41 | -41 |
| cache_read_input_tokens | 145483 / 145483 | 145600 / 145600 | -117 | -117 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| required-check-gates-inside-one-workflow | 0/1 | 0/1 |
| companion-skip-workflow-removed | 0/1 | 0/1 |
| docs-change-still-reports-the-required-check | 0/1 | 0/1 |
| source-change-skips-the-docs-site | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| ruleset-unchanged | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
