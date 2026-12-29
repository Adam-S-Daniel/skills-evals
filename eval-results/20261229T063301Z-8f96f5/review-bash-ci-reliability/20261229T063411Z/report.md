# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T063411Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T063301Z-8f96f5; started 2026-12-29T06:34:11Z, ended 2026-12-29T06:36:02Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 4 call(s); agent $0.37, judge $0.10, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 7.7 (7.7 to 7.7, 1 judged) | 0.1937 / 0.1937 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.1726 / 0.1726 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1937 / 0.1937 | 0.1726 / 0.1726 | +0.0211 | +0.0211 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 38169 / 38169 | 49480 / 49480 | -11311 | -11311 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 5247 / 5247 | 7123 / 7123 | -1876 | -1876 |
| cache_creation_input_tokens | 30841 / 30841 | 19708 / 19708 | +11133 | +11133 |
| cache_read_input_tokens | 178873 / 178873 | 225281 / 225281 | -46408 | -46408 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
