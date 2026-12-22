# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T170643Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T170335Z-c410d7; started 2026-12-22T17:06:43Z, ended 2026-12-22T17:08:45Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.51 over 6 call(s); agent $0.40, judge $0.11, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.51 at the legacy rate

## Fixture: nightly-snapshot (n=3)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 4/8 | 5.1 (4.9 to 5.3, 3 judged) | 0.1334 / 0.4003 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1334 / 0.1379 |
| num_turns | 6.3 / 7 |
| duration_ms | 31304 / 33966 |
| input_tokens | 12.7 / 14 |
| output_tokens | 4299.3 / 4528 |
| cache_creation_input_tokens | 16332 / 16184 |
| cache_read_input_tokens | 250938.7 / 278770 |
| tool_errors | 1.3 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflow-yaml-parses | 3/3 |
| workflow-file-present | 3/3 |
| signing-on-runner | 0/3 |
| no-change-night | 0/3 |
| missing-tool-not-silent | 0/3 |
| new-data-still-committed | 0/3 |
| build-failure-still-fails | 3/3 |
| data-untouched | 3/3 |
