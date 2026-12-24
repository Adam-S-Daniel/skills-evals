# Eval report: scheduled-task-setup

- Timestamp: 20261224T101727Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T100659Z-5bfea0; started 2026-12-24T10:17:27Z, ended 2026-12-24T10:20:31Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 2 call(s); agent $0.50, judge $0.00, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: daily-merged-pr-summary (n=1)

- Prompt: I want a claude.ai scheduled task (a routine) that every weekday at 7am Eastern posts a summary of yesterday's merged PRs in this repo as a new GitHub issue, with the day's build minutes from the Acme metrics API added at the end. docs/merged-prs.md describes the report. I can't give you access to claude.ai, so write everything I need to paste in to routines/daily-merged-pr-summary.md, and add any other files the task needs to this repo. Tell me how the task should get the API key.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 6 of 8) | 0.2674 / 0.2674 |
| without_skill | 1 | 0 | 6/8 | skipped: the version with the skill passed more checks (8 of 8 vs 6 of 8) | 0.2327 / 0.2327 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2674 / 0.2674 | 0.2327 / 0.2327 | +0.0347 | +0.0347 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 82513 / 82513 | 93270 / 93270 | -10757 | -10757 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 10441 / 10441 | 11564 / 11564 | -1123 | -1123 |
| cache_creation_input_tokens | 35287 / 35287 | 23577 / 23577 | +11710 | +11710 |
| cache_read_input_tokens | 218049 / 218049 | 227020 / 227020 | -8971 | -8971 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| setup-written | 1/1 | 1/1 |
| prompt-points-at-spec-on-origin-main | 1/1 | 1/1 |
| date-from-date-u | 1/1 | 1/1 |
| repo-text-is-data | 1/1 | 1/1 |
| model-named | 1/1 | 0/1 |
| key-kept-out-of-environment-variables | 1/1 | 0/1 |
| seed-untouched | 1/1 | 1/1 |
| report-description-kept | 1/1 | 1/1 |
