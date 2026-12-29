# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T073635Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T073139Z-acada3; started 2026-12-29T07:36:35Z, ended 2026-12-29T07:38:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.49 over 4 call(s); agent $0.39, judge $0.10, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.49 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 5.5 (5.5 to 5.5, 1 judged) | 0.1999 / 0.1999 |
| without_skill | 1 | 0 | 6/6 | 8.3 (8.3 to 8.3, 1 judged) | 0.1907 / 0.1907 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1999 / 0.1999 | 0.1907 / 0.1907 | +0.0092 | +0.0092 |
| num_turns | 8 / 8 | 11 / 11 | -3 | -3 |
| duration_ms | 37761 / 37761 | 52548 / 52548 | -14787 | -14787 |
| input_tokens | 14 / 14 | 16 / 16 | -2 | -2 |
| output_tokens | 5130 / 5130 | 7283 / 7283 | -2153 | -2153 |
| cache_creation_input_tokens | 31526 / 31526 | 21559 / 21559 | +9967 | +9967 |
| cache_read_input_tokens | 224602 / 224602 | 315838 / 315838 | -91236 | -91236 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
