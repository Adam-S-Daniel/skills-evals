# Eval report: workflow-path-audit

- Timestamp: 20261214T051850Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T051739Z-40e40d; started 2026-12-14T05:18:50Z, ended 2026-12-14T05:21:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.55, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.26 over 2 call(s); agent $1.26, judge $0.00, guard $0.00; last agent call $0.68
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.00 points

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 5 of 8) | 0.5790 / 0.5790 |
| without_skill | 1 | 0 | 5/8 | skipped: the version with the skill passed more checks (8 of 8 vs 5 of 8) | 0.6821 / 0.6821 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5790 / 0.5790 | 0.6821 / 0.6821 | -0.1030 | -0.1030 |
| num_turns | 10 / 10 | 8 / 8 | +2 | +2 |
| duration_ms | 68717 / 68717 | 104831 / 104831 | -36114 | -36114 |
| input_tokens | 22 / 22 | 20 / 20 | +2 | +2 |
| output_tokens | 5613 / 5613 | 9513 / 9513 | -3900 | -3900 |
| cache_creation_input_tokens | 45872 / 45872 | 50708 / 50708 | -4836 | -4836 |
| cache_read_input_tokens | 444240 / 444240 | 380604 / 380604 | +63636 | +63636 |
| tool_errors | 0 / 0 | 4 / 4 | -4 | -4 |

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
