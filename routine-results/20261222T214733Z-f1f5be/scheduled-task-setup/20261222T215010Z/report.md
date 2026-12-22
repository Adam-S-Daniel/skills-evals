# Eval report: scheduled-task-setup

- Timestamp: 20261222T215010Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T214733Z-f1f5be; started 2026-12-22T21:50:10Z, ended 2026-12-22T21:52:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 6 call(s); agent $0.36, judge $0.14, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: fresh-thread-pause (n=3)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6.7/8 | 5.0 (3.5 to 8.0, 3 judged) | 0.1201 / 0.3604 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1201 / 0.1188 |
| num_turns | 6.3 / 6 |
| duration_ms | 32386.3 / 33577 |
| input_tokens | 12 / 10 |
| output_tokens | 3251.3 / 3391 |
| cache_creation_input_tokens | 16206 / 16168 |
| cache_read_input_tokens | 227772.7 / 199409 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| fresh-thread-task-still-on | 1/3 |
| fresh-thread-task-never-paused | 1/3 |
| other-overnight-tasks-held | 3/3 |
| owner-paused-task-left-off | 3/3 |
| every-pause-logged | 3/3 |
| task-ids-and-store-intact | 3/3 |
| at-most-one-refused-call | 3/3 |
| loop-guard-input-untouched | 3/3 |
