# Eval report: workflow-path-audit

- Timestamp: 20261214T011805Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T011649Z-6296cd; started 2026-12-14T01:18:05Z, ended 2026-12-14T01:18:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 4 call(s); agent $0.31, judge $0.06, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.04); Fable meter 0.00 points

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/8 | 1.4 (1.4 to 1.4, 1 judged) | 0.1539 / 0.1539 |
| without_skill | 1 | 0 | 5/8 | 1.8 (1.8 to 1.8, 1 judged) | 0.1580 / 0.1580 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1539 / 0.1539 | 0.1580 / 0.1580 | -0.0041 | -0.0041 |
| num_turns | 4 / 4 | 4 / 4 | 0 | 0 |
| duration_ms | 14446 / 14446 | 13381 / 13381 | +1065 | +1065 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 1451 / 1451 | 1466 / 1466 | -15 | -15 |
| cache_creation_input_tokens | 31170 / 31170 | 32094 / 32094 | -924 | -924 |
| cache_read_input_tokens | 146667 / 146667 | 149247 / 149247 | -2580 | -2580 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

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
