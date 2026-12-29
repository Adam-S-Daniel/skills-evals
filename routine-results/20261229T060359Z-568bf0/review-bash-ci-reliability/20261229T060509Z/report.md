# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T060509Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T060359Z-568bf0; started 2026-12-29T06:05:09Z, ended 2026-12-29T06:07:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.35, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.2058 / 0.2058 |
| without_skill | 1 | 0 | 6/6 | 5.2 (5.2 to 5.2, 1 judged) | 0.1405 / 0.1405 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2058 / 0.2058 | 0.1405 / 0.1405 | +0.0653 | +0.0653 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 41848 / 41848 | 50602 / 50602 | -8754 | -8754 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 5687 / 5687 | 5254 / 5254 | +433 | +433 |
| cache_creation_input_tokens | 32731 / 32731 | 17427 / 17427 | +15304 | +15304 |
| cache_read_input_tokens | 179696 / 179696 | 182640 / 182640 | -2944 | -2944 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
