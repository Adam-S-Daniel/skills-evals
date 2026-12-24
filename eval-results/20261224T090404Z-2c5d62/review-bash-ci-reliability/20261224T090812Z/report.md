# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T090812Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T090404Z-2c5d62; started 2026-12-24T09:08:12Z, ended 2026-12-24T09:10:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 4 call(s); agent $0.37, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.9 (8.9 to 8.9, 1 judged) | 0.2340 / 0.2340 |
| without_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.1382 / 0.1382 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2340 / 0.2340 | 0.1382 / 0.1382 | +0.0958 | +0.0958 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 54548 / 54548 | 35889 / 35889 | +18659 | +18659 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 7281 / 7281 | 5107 / 5107 | +2174 | +2174 |
| cache_creation_input_tokens | 34648 / 34648 | 17242 / 17242 | +17406 | +17406 |
| cache_read_input_tokens | 225980 / 225980 | 181489 / 181489 | +44491 | +44491 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
