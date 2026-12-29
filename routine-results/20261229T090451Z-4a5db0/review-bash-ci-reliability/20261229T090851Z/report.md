# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T090851Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T090451Z-4a5db0; started 2026-12-29T09:08:51Z, ended 2026-12-29T09:10:37Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 2 call(s); agent $0.33, judge $0.00, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | skipped: the version with the skill passed more checks (6 of 6 vs 4 of 6) | 0.1961 / 0.1961 |
| without_skill | 1 | 0 | 4/6 | skipped: the version with the skill passed more checks (6 of 6 vs 4 of 6) | 0.1347 / 0.1347 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1961 / 0.1961 | 0.1347 / 0.1347 | +0.0614 | +0.0614 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 49824 / 49824 | 45990 / 45990 | +3834 | +3834 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 5286 / 5286 | 4894 / 4894 | +392 | +392 |
| cache_creation_input_tokens | 31333 / 31333 | 16847 / 16847 | +14486 | +14486 |
| cache_read_input_tokens | 179198 / 179198 | 183648 / 183648 | -4450 | -4450 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 0/1 |
| failed-run-reports-conclusion | 1/1 | 0/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
