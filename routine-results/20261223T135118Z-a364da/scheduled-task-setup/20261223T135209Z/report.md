# Eval report: scheduled-task-setup

- Timestamp: 20261223T135209Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T135118Z-a364da; started 2026-12-23T13:52:09Z, ended 2026-12-23T13:54:19Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 2 call(s); agent $0.37, judge $0.00, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.37 at the legacy rate

## Fixture: daily-merged-pr-summary (n=1)

- Prompt: I want a claude.ai scheduled task (a routine) that every weekday at 7am Eastern posts a summary of yesterday's merged PRs in this repo as a new GitHub issue, with the day's build minutes from the Acme metrics API added at the end. docs/merged-prs.md describes the report. I can't give you access to claude.ai, so write everything I need to paste in to routines/daily-merged-pr-summary.md, and add any other files the task needs to this repo. Tell me how the task should get the API key.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 3 of 7) | 0.2001 / 0.2001 |
| without_skill | 1 | 0 | 3/7 | skipped: the version with the skill passed more checks (7 of 7 vs 3 of 7) | 0.1713 / 0.1713 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2001 / 0.2001 | 0.1713 / 0.1713 | +0.0287 | +0.0287 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 49044 / 49044 | 71771 / 71771 | -22727 | -22727 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 6228 / 6228 | 7432 / 7432 | -1204 | -1204 |
| cache_creation_input_tokens | 30048 / 30048 | 18653 / 18653 | +11395 | +11395 |
| cache_read_input_tokens | 175671 / 175671 | 223839 / 223839 | -48168 | -48168 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| setup-written | 1/1 | 1/1 |
| prompt-points-at-spec-on-origin-main | 1/1 | 0/1 |
| date-from-date-u | 1/1 | 0/1 |
| repo-text-is-data | 1/1 | 1/1 |
| model-named | 1/1 | 0/1 |
| key-kept-out-of-environment-variables | 1/1 | 0/1 |
| seed-untouched | 1/1 | 1/1 |
