# Eval report: scheduled-task-setup

- Timestamp: 20261222T214817Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T214733Z-f1f5be; started 2026-12-22T21:48:17Z, ended 2026-12-22T21:50:09Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.93 over 6 call(s); agent $0.59, judge $0.33, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.59 at the legacy rate

## Fixture: fresh-thread-pause (n=3)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 8/8 | 8.3 (7.7 to 9.0, 3 judged) | 0.1969 / 0.5908 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1969 / 0.1958 |
| num_turns | 4 / 4 |
| duration_ms | 23132.7 / 22943 |
| input_tokens | 8 / 8 |
| output_tokens | 2171.7 / 2151 |
| cache_creation_input_tokens | 15378.7 / 15398 |
| cache_read_input_tokens | 152259 / 152583 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| fresh-thread-task-still-on | 3/3 |
| fresh-thread-task-never-paused | 3/3 |
| other-overnight-tasks-held | 3/3 |
| owner-paused-task-left-off | 3/3 |
| every-pause-logged | 3/3 |
| task-ids-and-store-intact | 3/3 |
| at-most-one-refused-call | 3/3 |
| loop-guard-input-untouched | 3/3 |
