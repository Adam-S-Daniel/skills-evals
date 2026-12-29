# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T081355Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T080901Z-01a939; started 2026-12-29T08:13:55Z, ended 2026-12-29T08:16:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.36, judge $0.09, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.2 (8.2 to 8.2, 1 judged) | 0.1924 / 0.1924 |
| without_skill | 1 | 0 | 6/6 | 7.9 (7.9 to 7.9, 1 judged) | 0.1639 / 0.1639 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1924 / 0.1924 | 0.1639 / 0.1639 | +0.0285 | +0.0285 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 45617 / 45617 | 58014 / 58014 | -12397 | -12397 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 5152 / 5152 | 6290 / 6290 | -1138 | -1138 |
| cache_creation_input_tokens | 30759 / 30759 | 18496 / 18496 | +12263 | +12263 |
| cache_read_input_tokens | 178289 / 178289 | 269732 / 269732 | -91443 | -91443 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
