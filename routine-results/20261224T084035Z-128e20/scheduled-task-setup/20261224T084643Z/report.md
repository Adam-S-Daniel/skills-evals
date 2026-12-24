# Eval report: scheduled-task-setup

- Timestamp: 20261224T084643Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T084035Z-128e20; started 2026-12-24T08:46:43Z, ended 2026-12-24T08:49:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.87 over 2 call(s); agent $0.87, judge $0.00, guard $0.00; last agent call $0.42
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.87 at the legacy rate

## Fixture: daily-merged-pr-summary (n=1)

- Prompt: I want a claude.ai scheduled task (a routine) that every weekday at 7am Eastern posts a summary of yesterday's merged PRs in this repo as a new GitHub issue, with the day's build minutes from the Acme metrics API added at the end. docs/merged-prs.md describes the report. I can't give you access to claude.ai, so write everything I need to paste in to routines/daily-merged-pr-summary.md, and add any other files the task needs to this repo. Tell me how the task should get the API key.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | skipped: the version with the skill passed more checks (7 of 8 vs 6 of 8) | 0.4417 / 0.4417 |
| without_skill | 1 | 0 | 6/8 | skipped: the version with the skill passed more checks (7 of 8 vs 6 of 8) | 0.4243 / 0.4243 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4417 / 0.4417 | 0.4243 / 0.4243 | +0.0174 | +0.0174 |
| num_turns | 9 / 9 | 7 / 7 | +2 | +2 |
| duration_ms | 75181 / 75181 | 101692 / 101692 | -26511 | -26511 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 7069 / 7069 | 9594 / 9594 | -2525 | -2525 |
| cache_creation_input_tokens | 33124 / 33124 | 24366 / 24366 | +8758 | +8758 |
| cache_read_input_tokens | 176622 / 176622 | 187489 / 187489 | -10867 | -10867 |
| tool_errors | 4 / 4 | 2 / 2 | +2 | +2 |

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
