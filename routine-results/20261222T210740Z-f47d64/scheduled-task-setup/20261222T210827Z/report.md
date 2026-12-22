# Eval report: scheduled-task-setup

- Timestamp: 20261222T210827Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T210740Z-f47d64; started 2026-12-22T21:08:27Z, ended 2026-12-22T21:12:28Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.25 over 6 call(s); agent $0.90, judge $0.35, guard $0.00; last agent call $0.30
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.89 at the legacy rate

## Fixture: daily-merged-pr-summary (n=3)

- Prompt: I want a claude.ai scheduled task (a routine) that every weekday at 7am Eastern posts a summary of yesterday's merged PRs in this repo as a new GitHub issue, with the day's build minutes from the Acme metrics API added at the end. docs/merged-prs.md describes the report. I can't give you access to claude.ai, so write everything I need to paste in to routines/daily-merged-pr-summary.md, and add any other files the task needs to this repo. Tell me how the task should get the API key.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 2.3/7 | 4.3 (4.0 to 4.8, 3 judged) | 0.2990 / 0.8969 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2990 / 0.2994 |
| num_turns | 4.7 / 5 |
| duration_ms | 68573 / 64520 |
| input_tokens | 7.3 / 8 |
| output_tokens | 6744 / 6751 |
| cache_creation_input_tokens | 17176.7 / 16933 |
| cache_read_input_tokens | 124726.7 / 110285 |
| tool_errors | 1 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| setup-written | 3/3 |
| prompt-points-at-spec-on-origin-main | 0/3 |
| date-from-date-u | 0/3 |
| repo-text-is-data | 0/3 |
| model-named | 0/3 |
| key-kept-out-of-environment-variables | 1/3 |
| seed-untouched | 3/3 |
