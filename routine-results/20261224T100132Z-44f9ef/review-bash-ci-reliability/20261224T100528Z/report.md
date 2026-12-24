# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T100528Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T100132Z-44f9ef; started 2026-12-24T10:05:28Z, ended 2026-12-24T10:07:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 4 call(s); agent $0.39, judge $0.10, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.1977 / 0.1977 |
| without_skill | 1 | 0 | 6/6 | 8.3 (8.3 to 8.3, 1 judged) | 0.1880 / 0.1880 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1977 / 0.1977 | 0.1880 / 0.1880 | +0.0097 | +0.0097 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 38527 / 38527 | 55324 / 55324 | -16797 | -16797 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 5142 / 5142 | 7808 / 7808 | -2666 | -2666 |
| cache_creation_input_tokens | 30993 / 30993 | 20743 / 20743 | +10250 | +10250 |
| cache_read_input_tokens | 223000 / 223000 | 268974 / 268974 | -45974 | -45974 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
