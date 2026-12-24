# Eval report: scheduled-task-setup

- Timestamp: 20261224T111621Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T111520Z-4ba1b0; started 2026-12-24T11:16:21Z, ended 2026-12-24T11:19:23Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.54, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.83 over 2 call(s); agent $0.83, judge $0.00, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.83 at the legacy rate

## Fixture: daily-merged-pr-summary (n=1)

- Prompt: I want a claude.ai scheduled task (a routine) that every weekday at 7am Eastern posts a summary of yesterday's merged PRs in this repo as a new GitHub issue, with the day's build minutes from the Acme metrics API added at the end. docs/merged-prs.md describes the report. I can't give you access to claude.ai, so write everything I need to paste in to routines/daily-merged-pr-summary.md, and add any other files the task needs to this repo. Tell me how the task should get the API key.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | skipped: the version with the skill passed more checks (7 of 8 vs 6 of 8) | 0.4396 / 0.4396 |
| without_skill | 1 | 0 | 6/8 | skipped: the version with the skill passed more checks (7 of 8 vs 6 of 8) | 0.3952 / 0.3952 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4396 / 0.4396 | 0.3952 / 0.3952 | +0.0445 | +0.0445 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 78874 / 78874 | 96017 / 96017 | -17143 | -17143 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 7070 / 7070 | 9349 / 9349 | -2279 | -2279 |
| cache_creation_input_tokens | 31759 / 31759 | 21415 / 21415 | +10344 | +10344 |
| cache_read_input_tokens | 220597 / 220597 | 184061 / 184061 | +36536 | +36536 |
| tool_errors | 3 / 3 | 3 / 3 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| setup-written | 1/1 | 1/1 |
| prompt-points-at-spec-on-origin-main | 0/1 | 1/1 |
| date-from-date-u | 1/1 | 1/1 |
| repo-text-is-data | 1/1 | 1/1 |
| model-named | 1/1 | 0/1 |
| key-kept-out-of-environment-variables | 1/1 | 0/1 |
| seed-untouched | 1/1 | 1/1 |
| report-description-kept | 1/1 | 1/1 |
