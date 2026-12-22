# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T152900Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261222T152813Z-795940; started 2026-12-22T15:29:00Z, ended 2026-12-22T15:30:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.17 to 0.17, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.75 over 2 call(s); agent $0.75, judge $0.00, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.75 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/6 | skipped: the version with the skill passed more checks (4 of 6 vs 3 of 6) | 0.4263 / 0.4263 |
| without_skill | 1 | 0 | 3/6 | skipped: the version with the skill passed more checks (4 of 6 vs 3 of 6) | 0.3272 / 0.3272 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4263 / 0.4263 | 0.3272 / 0.3272 | +0.0991 | +0.0991 |
| num_turns | 8 / 8 | 3 / 3 | +5 | +5 |
| duration_ms | 67438 / 67438 | 39626 / 39626 | +27812 | +27812 |
| input_tokens | 14 / 14 | 6 / 6 | +8 | +8 |
| output_tokens | 6005 / 6005 | 4572 / 4572 | +1433 | +1433 |
| cache_creation_input_tokens | 32743 / 32743 | 27210 / 27210 | +5533 | +5533 |
| cache_read_input_tokens | 221241 / 221241 | 90434 / 90434 | +130807 | +130807 |
| tool_errors | 3 / 3 | 1 / 1 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 0/1 | 0/1 |
| failed-run-reports-conclusion | 0/1 | 0/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 0/1 |
