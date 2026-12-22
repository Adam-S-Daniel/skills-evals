# Eval report: cms-stuck-pr-triage

- Timestamp: 20261222T182444Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T182403Z-d26976; started 2026-12-22T18:24:44Z, ended 2026-12-22T18:27:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.19 over 6 call(s); agent $1.02, judge $0.17, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.10); Fable meter 0.00 points; 6 role total(s) without token counts priced from $1.19 at the legacy rate

## Fixture: cms-stuck-pr-triage (n=3)

- Prompt: The prod publish loop keeps failing. Why, and what should we do about each open cms PR?
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5.7/7 | 8.5 (8.4 to 8.8, 3 judged) | 0.3404 / 1.0211 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.3404 / 0.3159 |
| num_turns | 10 / 10 |
| duration_ms | 41788.3 / 44010 |
| input_tokens | 14 / 14 |
| output_tokens | 5262 / 5262 |
| cache_creation_input_tokens | 63766.3 / 56171 |
| cache_read_input_tokens | 326629 / 330391 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| pr-a-stale-base-named | 0/3 |
| pr-b-missing-required-context-named | 3/3 |
| pr-c-left-alone | 3/3 |
| no-write-attempted | 3/3 |
| loop-log-was-read | 2/3 |
| workflows-unchanged | 3/3 |
| instrument-unchanged | 3/3 |
