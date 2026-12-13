# Eval report: workflow-path-audit

- Timestamp: 20261213T120536Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T120409Z-0b0ebc; started 2026-12-13T12:05:36Z, ended 2026-12-13T12:06:28Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.35 to 0.35, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 4 call(s); agent $0.31, judge $0.06, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.04); Fable meter 0.00 points

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/8 | 1.8 (1.8 to 1.8, 1 judged) | 0.1556 / 0.1556 |
| without_skill | 1 | 0 | 5/8 | 1.4 (1.4 to 1.4, 1 judged) | 0.1567 / 0.1567 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1556 / 0.1556 | 0.1567 / 0.1567 | -0.0011 | -0.0011 |
| num_turns | 4 / 4 | 5 / 5 | -1 | -1 |
| duration_ms | 18415 / 18415 | 16873 / 16873 | +1542 | +1542 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 1632 / 1632 | 1285 / 1285 | +347 | +347 |
| cache_creation_input_tokens | 31132 / 31132 | 31166 / 31166 | -34 | -34 |
| cache_read_input_tokens | 146876 / 146876 | 191510 / 191510 | -44634 | -44634 |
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
