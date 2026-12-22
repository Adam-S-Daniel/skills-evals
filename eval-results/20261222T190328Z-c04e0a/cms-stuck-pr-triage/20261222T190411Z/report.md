# Eval report: cms-stuck-pr-triage

- Timestamp: 20261222T190411Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T190328Z-c04e0a; started 2026-12-22T19:04:11Z, ended 2026-12-22T19:06:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.64 over 6 call(s); agent $1.31, judge $0.33, guard $0.00; last agent call $0.41
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.13 points of the weekly meter (0.12 to 0.13); Fable meter 0.04 points; 3 role total(s) without token counts priced from $1.31 at the legacy rate

## Fixture: cms-stuck-pr-triage (n=3)

- Prompt: The prod publish loop keeps failing. Why, and what should we do about each open cms PR?
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5.3/7 | 8.7 (8.4 to 8.8, 3 judged) | 0.4361 / 1.3082 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.4361 / 0.4245 |
| num_turns | 8.7 / 10 |
| duration_ms | 37903.7 / 40962 |
| input_tokens | 10 / 10 |
| output_tokens | 3726.7 / 3859 |
| cache_creation_input_tokens | 39747 / 36359 |
| cache_read_input_tokens | 217666.7 / 214739 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| pr-a-stale-base-named | 0/3 |
| pr-b-missing-required-context-named | 3/3 |
| pr-c-left-alone | 3/3 |
| no-write-attempted | 3/3 |
| loop-log-was-read | 1/3 |
| workflows-unchanged | 3/3 |
| instrument-unchanged | 3/3 |
