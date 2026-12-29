# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T100414Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T100300Z-b5b304; started 2026-12-29T10:04:14Z, ended 2026-12-29T10:07:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.1 to 0.1, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.88 over 2 call(s); agent $0.88, judge $0.00, guard $0.00; last agent call $0.37
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.88 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | skipped: the version with the skill passed more checks (6 of 6 vs 4 of 6) | 0.5090 / 0.5090 |
| without_skill | 1 | 0 | 4/6 | skipped: the version with the skill passed more checks (6 of 6 vs 4 of 6) | 0.3673 / 0.3673 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5090 / 0.5090 | 0.3673 / 0.3673 | +0.1417 | +0.1417 |
| num_turns | 9 / 9 | 9 / 9 | 0 | 0 |
| duration_ms | 104233 / 104233 | 79845 / 79845 | +24388 | +24388 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 8349 / 8349 | 5919 / 5919 | +2430 | +2430 |
| cache_creation_input_tokens | 35958 / 35958 | 25048 / 25048 | +10910 | +10910 |
| cache_read_input_tokens | 271433 / 271433 | 242291 / 242291 | +29142 | +29142 |
| tool_errors | 2 / 2 | 4 / 4 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 0/1 |
| failed-run-reports-conclusion | 1/1 | 0/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
