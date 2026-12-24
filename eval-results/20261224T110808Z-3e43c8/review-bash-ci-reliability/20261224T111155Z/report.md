# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T111155Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T110808Z-3e43c8; started 2026-12-24T11:11:55Z, ended 2026-12-24T11:13:27Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.54, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.32, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 5.0 (5.0 to 5.0, 1 judged) | 0.1720 / 0.1720 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.1447 / 0.1447 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1720 / 0.1720 | 0.1447 / 0.1447 | +0.0273 | +0.0273 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 29980 / 29980 | 38652 / 38652 | -8672 | -8672 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 4155 / 4155 | 5199 / 5199 | -1044 | -1044 |
| cache_creation_input_tokens | 29224 / 29224 | 17552 / 17552 | +11672 | +11672 |
| cache_read_input_tokens | 135200 / 135200 | 225012 / 225012 | -89812 | -89812 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
