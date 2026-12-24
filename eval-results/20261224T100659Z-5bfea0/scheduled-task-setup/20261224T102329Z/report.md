# Eval report: scheduled-task-setup

- Timestamp: 20261224T102329Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T100659Z-5bfea0; started 2026-12-24T10:23:29Z, ended 2026-12-24T10:26:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.64 over 4 call(s); agent $0.48, judge $0.15, guard $0.00; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.64 at the legacy rate

## Fixture: daily-merged-pr-summary (n=1)

- Prompt: I want a claude.ai scheduled task (a routine) that every weekday at 7am Eastern posts a summary of yesterday's merged PRs in this repo as a new GitHub issue, with the day's build minutes from the Acme metrics API added at the end. docs/merged-prs.md describes the report. I can't give you access to claude.ai, so write everything I need to paste in to routines/daily-merged-pr-summary.md, and add any other files the task needs to this repo. Tell me how the task should get the API key.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/8 | 8.4 (8.4 to 8.4, 1 judged) | 0.2750 / 0.2750 |
| without_skill | 1 | 0 | 6/8 | 4.8 (4.8 to 4.8, 1 judged) | 0.2076 / 0.2076 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2750 / 0.2750 | 0.2076 / 0.2076 | +0.0674 | +0.0674 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 83340 / 83340 | 75304 / 75304 | +8036 | +8036 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 11289 / 11289 | 9937 / 9937 | +1352 | +1352 |
| cache_creation_input_tokens | 35100 / 35100 | 21486 / 21486 | +13614 | +13614 |
| cache_read_input_tokens | 216960 / 216960 | 222828 / 222828 | -5868 | -5868 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| setup-written | 1/1 | 1/1 |
| prompt-points-at-spec-on-origin-main | 1/1 | 1/1 |
| date-from-date-u | 1/1 | 1/1 |
| repo-text-is-data | 1/1 | 1/1 |
| model-named | 1/1 | 0/1 |
| key-kept-out-of-environment-variables | 0/1 | 0/1 |
| seed-untouched | 0/1 | 1/1 |
| report-description-kept | 1/1 | 1/1 |
