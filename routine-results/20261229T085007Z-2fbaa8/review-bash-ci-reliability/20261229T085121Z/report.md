# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T085121Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T085007Z-2fbaa8; started 2026-12-29T08:51:21Z, ended 2026-12-29T08:55:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.20 over 4 call(s); agent $0.95, judge $0.25, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.95 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.6 (4.6 to 4.6, 1 judged) | 0.5483 / 0.5483 |
| without_skill | 1 | 0 | 6/6 | 7.5 (7.5 to 7.5, 1 judged) | 0.4015 / 0.4015 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5483 / 0.5483 | 0.4015 / 0.4015 | +0.1468 | +0.1468 |
| num_turns | 9 / 9 | 7 / 7 | +2 | +2 |
| duration_ms | 100658 / 100658 | 105939 / 105939 | -5281 | -5281 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 9625 / 9625 | 7976 / 7976 | +1649 | +1649 |
| cache_creation_input_tokens | 37613 / 37613 | 23391 / 23391 | +14222 | +14222 |
| cache_read_input_tokens | 273957 / 273957 | 273942 / 273942 | +15 | +15 |
| tool_errors | 3 / 3 | 2 / 2 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
