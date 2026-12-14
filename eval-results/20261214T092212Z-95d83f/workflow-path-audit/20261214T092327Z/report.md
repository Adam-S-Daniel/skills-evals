# Eval report: workflow-path-audit

- Timestamp: 20261214T092327Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T092212Z-95d83f; started 2026-12-14T09:23:27Z, ended 2026-12-14T09:26:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.29 over 2 call(s); agent $1.29, judge $0.00, guard $0.00; last agent call $0.71
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.00 points

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 5 of 8) | 0.5894 / 0.5894 |
| without_skill | 1 | 0 | 5/8 | skipped: the version with the skill passed more checks (8 of 8 vs 5 of 8) | 0.7055 / 0.7055 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5894 / 0.5894 | 0.7055 / 0.7055 | -0.1161 | -0.1161 |
| num_turns | 12 / 12 | 10 / 10 | +2 | +2 |
| duration_ms | 68661 / 68661 | 114581 / 114581 | -45920 | -45920 |
| input_tokens | 26 / 26 | 24 / 24 | +2 | +2 |
| output_tokens | 5503 / 5503 | 9284 / 9284 | -3781 | -3781 |
| cache_creation_input_tokens | 45069 / 45069 | 51345 / 51345 | -6276 | -6276 |
| cache_read_input_tokens | 550777 / 550777 | 494809 / 494809 | +55968 | +55968 |
| tool_errors | 0 / 0 | 3 / 3 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| required-check-gates-inside-one-workflow | 1/1 | 0/1 |
| companion-skip-workflow-removed | 1/1 | 0/1 |
| docs-change-still-reports-the-required-check | 1/1 | 0/1 |
| source-change-skips-the-docs-site | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| ruleset-unchanged | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
