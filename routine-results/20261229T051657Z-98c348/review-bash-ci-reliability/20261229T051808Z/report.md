# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T051808Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T051657Z-98c348; started 2026-12-29T05:18:08Z, ended 2026-12-29T05:20:05Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 4 call(s); agent $0.39, judge $0.09, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.2417 / 0.2417 |
| without_skill | 1 | 0 | 6/6 | 5.0 (5.0 to 5.0, 1 judged) | 0.1447 / 0.1447 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2417 / 0.2417 | 0.1447 / 0.1447 | +0.0969 | +0.0969 |
| num_turns | 9 / 9 | 9 / 9 | 0 | 0 |
| duration_ms | 59468 / 59468 | 38181 / 38181 | +21287 | +21287 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 7631 / 7631 | 5464 / 5464 | +2167 | +2167 |
| cache_creation_input_tokens | 34535 / 34535 | 17950 / 17950 | +16585 | +16585 |
| cache_read_input_tokens | 271826 / 271826 | 182883 / 182883 | +88943 | +88943 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
