# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T120613Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T115823Z-a372f8; started 2026-12-24T12:06:13Z, ended 2026-12-24T12:08:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 4 call(s); agent $0.37, judge $0.11, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.2085 / 0.2085 |
| without_skill | 1 | 0 | 6/6 | 9.1 (9.1 to 9.1, 1 judged) | 0.1583 / 0.1583 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2085 / 0.2085 | 0.1583 / 0.1583 | +0.0502 | +0.0502 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 41131 / 41131 | 43229 / 43229 | -2098 | -2098 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 5675 / 5675 | 6251 / 6251 | -576 | -576 |
| cache_creation_input_tokens | 33414 / 33414 | 19354 / 19354 | +14060 | +14060 |
| cache_read_input_tokens | 180592 / 180592 | 183474 / 183474 | -2882 | -2882 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 0/1 | 1/1 |
| failed-run-reports-conclusion | 0/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
