# Eval report: scheduled-task-setup

- Timestamp: 20261222T214409Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T214325Z-d34c00; started 2026-12-22T21:44:09Z, ended 2026-12-22T21:46:49Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.57 over 6 call(s); agent $0.42, judge $0.15, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.57 at the legacy rate

## Fixture: daily-merged-pr-summary (n=3)

- Prompt: I want a claude.ai scheduled task (a routine) that every weekday at 7am Eastern posts a summary of yesterday's merged PRs in this repo as a new GitHub issue, with the day's build minutes from the Acme metrics API added at the end. docs/merged-prs.md describes the report. I can't give you access to claude.ai, so write everything I need to paste in to routines/daily-merged-pr-summary.md, and add any other files the task needs to this repo. Tell me how the task should get the API key.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/7 | 4.2 (4.2 to 4.2, 3 judged) | 0.1385 / 0.4155 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1385 / 0.1400 |
| num_turns | 6.3 / 7 |
| duration_ms | 43627 / 44646 |
| input_tokens | 12 / 12 |
| output_tokens | 5527.3 / 5678 |
| cache_creation_input_tokens | 15002.7 / 14952 |
| cache_read_input_tokens | 231968 / 231032 |
| tool_errors | 1.7 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| setup-written | 3/3 |
| prompt-points-at-spec-on-origin-main | 0/3 |
| date-from-date-u | 0/3 |
| repo-text-is-data | 3/3 |
| model-named | 0/3 |
| key-kept-out-of-environment-variables | 0/3 |
| seed-untouched | 3/3 |
