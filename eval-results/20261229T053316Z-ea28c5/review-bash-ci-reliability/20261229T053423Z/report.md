# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T053423Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T053316Z-ea28c5; started 2026-12-29T05:34:23Z, ended 2026-12-29T05:36:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 4 call(s); agent $0.37, judge $0.10, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.1998 / 0.1998 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.1693 / 0.1693 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1998 / 0.1998 | 0.1693 / 0.1693 | +0.0305 | +0.0305 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 40090 / 40090 | 47088 / 47088 | -6998 | -6998 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 5454 / 5454 | 6523 / 6523 | -1069 | -1069 |
| cache_creation_input_tokens | 31803 / 31803 | 20301 / 20301 | +11502 | +11502 |
| cache_read_input_tokens | 179977 / 179977 | 228149 / 228149 | -48172 | -48172 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
