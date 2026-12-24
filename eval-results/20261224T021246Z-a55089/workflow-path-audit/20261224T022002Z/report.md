# Eval report: workflow-path-audit

- Timestamp: 20261224T022002Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T021246Z-a55089; started 2026-12-24T02:20:02Z, ended 2026-12-24T02:21:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.35 to 0.35, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.56 over 2 call(s); agent $0.56, judge $0.00, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.56 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.2281 / 0.2281 |
| without_skill | 1 | 0 | 7/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.3281 / 0.3281 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2281 / 0.2281 | 0.3281 / 0.3281 | -0.1001 | -0.1001 |
| num_turns | 9 / 9 | 8 / 8 | +1 | +1 |
| duration_ms | 37254 / 37254 | 59654 / 59654 | -22400 | -22400 |
| input_tokens | 14 / 14 | 16 / 16 | -2 | -2 |
| output_tokens | 4965 / 4965 | 8370 / 8370 | -3405 | -3405 |
| cache_creation_input_tokens | 38367 / 38367 | 50177 / 50177 | -11810 | -11810 |
| cache_read_input_tokens | 249280 / 249280 | 436925 / 436925 | -187645 | -187645 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| required-check-gates-inside-one-workflow | 1/1 | 1/1 |
| companion-skip-workflow-removed | 1/1 | 1/1 |
| docs-change-still-reports-the-required-check | 1/1 | 1/1 |
| source-change-skips-the-docs-site | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| ruleset-unchanged | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 0/1 |
