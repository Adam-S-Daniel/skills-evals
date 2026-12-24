# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T091658Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T090404Z-2c5d62; started 2026-12-24T09:16:58Z, ended 2026-12-24T09:18:41Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 4 call(s); agent $0.35, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/6 | 7.4 (7.4 to 7.4, 1 judged) | 0.2139 / 0.2139 |
| without_skill | 1 | 0 | 6/6 | 8.3 (8.3 to 8.3, 1 judged) | 0.1399 / 0.1399 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2139 / 0.2139 | 0.1399 / 0.1399 | +0.0740 | +0.0740 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 42373 / 42373 | 36806 / 36806 | +5567 | +5567 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 5895 / 5895 | 5141 / 5141 | +754 | +754 |
| cache_creation_input_tokens | 33062 / 33062 | 17568 / 17568 | +15494 | +15494 |
| cache_read_input_tokens | 226717 / 226717 | 182309 / 182309 | +44408 | +44408 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 0/1 | 1/1 |
| failed-run-reports-conclusion | 0/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
