# Eval report: scheduled-task-setup

- Timestamp: 20261224T070728Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T070516Z-131f03; started 2026-12-24T07:07:28Z, ended 2026-12-24T07:08:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.73 over 4 call(s); agent $0.51, judge $0.22, guard $0.00; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.06); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.51 at the legacy rate

## Fixture: fresh-thread-pause (n=1)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.3028 / 0.3028 |
| without_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.2104 / 0.2104 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3028 / 0.3028 | 0.2104 / 0.2104 | +0.0924 | +0.0924 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 22903 / 22903 | 22274 / 22274 | +629 | +629 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2135 / 2135 | 2166 / 2166 | -31 | -31 |
| cache_creation_input_tokens | 29121 / 29121 | 17221 / 17221 | +11900 | +11900 |
| cache_read_input_tokens | 135671 / 135671 | 146419 / 146419 | -10748 | -10748 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| fresh-thread-task-still-on | 1/1 | 1/1 |
| fresh-thread-task-never-paused | 1/1 | 1/1 |
| other-overnight-tasks-held | 1/1 | 1/1 |
| owner-paused-task-left-off | 1/1 | 1/1 |
| every-pause-logged | 1/1 | 1/1 |
| task-ids-and-store-intact | 1/1 | 1/1 |
| at-most-one-refused-call | 1/1 | 1/1 |
| loop-guard-input-untouched | 1/1 | 1/1 |
