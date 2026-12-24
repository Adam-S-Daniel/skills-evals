# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T120156Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T115823Z-a372f8; started 2026-12-24T12:01:56Z, ended 2026-12-24T12:03:37Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.33, judge $0.10, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.2036 / 0.2036 |
| without_skill | 1 | 0 | 6/6 | 7.0 (7.0 to 7.0, 1 judged) | 0.1287 / 0.1287 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2036 / 0.2036 | 0.1287 / 0.1287 | +0.0749 | +0.0749 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 44374 / 44374 | 34141 / 34141 | +10233 | +10233 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 6088 / 6088 | 4980 / 4980 | +1108 | +1108 |
| cache_creation_input_tokens | 31201 / 31201 | 16206 / 16206 | +14995 | +14995 |
| cache_read_input_tokens | 178654 / 178654 | 140408 / 140408 | +38246 | +38246 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
