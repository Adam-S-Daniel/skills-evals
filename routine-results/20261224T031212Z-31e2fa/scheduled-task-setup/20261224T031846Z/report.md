# Eval report: scheduled-task-setup

- Timestamp: 20261224T031846Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031212Z-31e2fa; started 2026-12-24T03:18:46Z, ended 2026-12-24T03:20:04Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.76 over 4 call(s); agent $0.54, judge $0.22, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.54 at the legacy rate

## Fixture: fresh-thread-pause (n=1)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.3 (9.3 to 9.3, 1 judged) | 0.3177 / 0.3177 |
| without_skill | 1 | 0 | 8/8 | 9.2 (9.2 to 9.2, 1 judged) | 0.2209 / 0.2209 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3177 / 0.3177 | 0.2209 / 0.2209 | +0.0967 | +0.0967 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 23463 / 23463 | 23045 / 23045 | +418 | +418 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2349 / 2349 | 2514 / 2514 | -165 | -165 |
| cache_creation_input_tokens | 30388 / 30388 | 17655 / 17655 | +12733 | +12733 |
| cache_read_input_tokens | 137838 / 137838 | 146978 / 146978 | -9140 | -9140 |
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
