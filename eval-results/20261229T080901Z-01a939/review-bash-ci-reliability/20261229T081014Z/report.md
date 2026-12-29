# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T081014Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T080901Z-01a939; started 2026-12-29T08:10:14Z, ended 2026-12-29T08:13:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.12 over 4 call(s); agent $0.85, judge $0.26, guard $0.00; last agent call $0.42
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.08 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.85 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 6.5 (6.5 to 6.5, 1 judged) | 0.4386 / 0.4386 |
| without_skill | 1 | 0 | 6/6 | 7.5 (7.5 to 7.5, 1 judged) | 0.4151 / 0.4151 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4386 / 0.4386 | 0.4151 / 0.4151 | +0.0235 | +0.0235 |
| num_turns | 8 / 8 | 9 / 9 | -1 | -1 |
| duration_ms | 91530 / 91530 | 93044 / 93044 | -1514 | -1514 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 6190 / 6190 | 8251 / 8251 | -2061 | -2061 |
| cache_creation_input_tokens | 33724 / 33724 | 24311 / 24311 | +9413 | +9413 |
| cache_read_input_tokens | 224707 / 224707 | 277502 / 277502 | -52795 | -52795 |
| tool_errors | 2 / 2 | 3 / 3 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
