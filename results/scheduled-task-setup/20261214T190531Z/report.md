# Eval report: scheduled-task-setup

- Timestamp: 20261214T190531Z
- Trials per arm: 1
- Run: billing api, runner actions, location cloud, id 49367715589; started 2026-12-14T19:05:31Z, ended 2026-12-14T19:06:41Z
- Account meter: no change recorded (API-billed run: the subscription's account meter does not apply)
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.17 over 2 call(s); agent $0.17, judge $0.00, guard $0.00; last agent call $0.06
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points

## Fixture: daily-merged-pr-summary (n=1)

- Prompt: I want a claude.ai scheduled task (a routine) that every weekday at 7am Eastern posts a summary of yesterday's merged PRs in this repo as a new GitHub issue, with the day's build minutes from the Acme metrics API added at the end. docs/merged-prs.md describes the report. I can't give you access to claude.ai, so write everything I need to paste in to routines/daily-merged-pr-summary.md, and add any other files the task needs to this repo. Tell me how the task should get the API key.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 3 of 7) | 0.1072 / 0.1072 |
| without_skill | 1 | 0 | 3/7 | skipped: the version with the skill passed more checks (7 of 7 vs 3 of 7) | 0.0650 / 0.0650 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1072 / 0.1072 | 0.0650 / 0.0650 | +0.0422 | +0.0422 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 41194 / 41194 | 21098 / 21098 | +20096 | +20096 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 5761 / 5761 | 2853 / 2853 | +2908 | +2908 |
| cache_creation_input_tokens | 16472 / 16472 | 11388 / 11388 | +5084 | +5084 |
| cache_read_input_tokens | 83593 / 83593 | 79374 / 79374 | +4219 | +4219 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| setup-written | 1/1 | 1/1 |
| prompt-points-at-spec-on-origin-main | 1/1 | 0/1 |
| date-from-date-u | 1/1 | 0/1 |
| repo-text-is-data | 1/1 | 1/1 |
| model-named | 1/1 | 0/1 |
| key-kept-out-of-environment-variables | 1/1 | 0/1 |
| seed-untouched | 1/1 | 1/1 |
