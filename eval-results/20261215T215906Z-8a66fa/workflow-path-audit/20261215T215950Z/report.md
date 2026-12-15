# Eval report: workflow-path-audit

- Timestamp: 20261215T215950Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261215T215906Z-8a66fa; started 2026-12-15T21:59:50Z, ended 2026-12-15T22:02:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 6 call(s); agent $0.63, judge $0.00, guard $0.00; last agent call $0.05
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.07); Fable meter 0.00 points

## Fixture: companion-skip-pair (n=3)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.348 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 3 | 0 | 8/8 | skipped: the version with the skill passed more checks (24 of 24 vs 18 of 24) | 0.1136 / 0.3407 |
| without_skill | 3 | 0 | 6/8 | skipped: the version with the skill passed more checks (24 of 24 vs 18 of 24) | 0.0962 / 0.2887 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1136 / 0.0825 | 0.0962 / 0.0730 | +0.0174 | +0.0095 |
| num_turns | 6.7 / 7 | 4.7 / 5 | +2 | +2 |
| duration_ms | 19252.3 / 19340 | 20172.3 / 18500 | -920 | +840 |
| input_tokens | 12.7 / 12 | 9.3 / 10 | +3.3 | +2 |
| output_tokens | 2294.7 / 2305 | 2020.7 / 1616 | +274 | +689 |
| cache_creation_input_tokens | 16520.3 / 9047 | 14040.7 / 5489 | +2479.7 | +3558 |
| cache_read_input_tokens | 245260 / 240581 | 198393.7 / 197380 | +46866.3 | +43201 |
| tool_errors | 0.3 / 0 | 0 / 0 | +0.3 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| required-check-gates-inside-one-workflow | 3/3 | 1/3 |
| companion-skip-workflow-removed | 3/3 | 1/3 |
| docs-change-still-reports-the-required-check | 3/3 | 1/3 |
| source-change-skips-the-docs-site | 3/3 | 3/3 |
| workflows-still-parse | 3/3 | 3/3 |
| event-only-workflows-unfiltered | 3/3 | 3/3 |
| ruleset-unchanged | 3/3 | 3/3 |
| project-files-unchanged | 3/3 | 3/3 |
