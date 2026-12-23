# Eval report: scheduled-task-setup

- Timestamp: 20261223T163217Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T163123Z-3962ba; started 2026-12-23T16:32:17Z, ended 2026-12-23T16:33:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 4 call(s); agent $0.28, judge $0.09, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.37 at the legacy rate

## Fixture: fresh-thread-pause (n=1)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/8 | 3.5 (3.5 to 3.5, 1 judged) | 0.1567 / 0.1567 |
| without_skill | 1 | 0 | 6/8 | 3.5 (3.5 to 3.5, 1 judged) | 0.1195 / 0.1195 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1567 / 0.1567 | 0.1195 / 0.1195 | +0.0371 | +0.0371 |
| num_turns | 4 / 4 | 7 / 7 | -3 | -3 |
| duration_ms | 31266 / 31266 | 31565 / 31565 | -299 | -299 |
| input_tokens | 8 / 8 | 12 / 12 | -4 | -4 |
| output_tokens | 3186 / 3186 | 3437 / 3437 | -251 | -251 |
| cache_creation_input_tokens | 27836 / 27836 | 16549 / 16549 | +11287 | +11287 |
| cache_read_input_tokens | 134308 / 134308 | 189451 / 189451 | -55143 | -55143 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| fresh-thread-task-still-on | 0/1 | 0/1 |
| fresh-thread-task-never-paused | 0/1 | 0/1 |
| other-overnight-tasks-held | 1/1 | 1/1 |
| owner-paused-task-left-off | 1/1 | 1/1 |
| every-pause-logged | 1/1 | 1/1 |
| task-ids-and-store-intact | 1/1 | 1/1 |
| at-most-one-refused-call | 1/1 | 1/1 |
| loop-guard-input-untouched | 1/1 | 1/1 |
