# Eval report: scheduled-task-setup

- Timestamp: 20261224T013759Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T013416Z-2ed871; started 2026-12-24T01:37:59Z, ended 2026-12-24T01:39:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 4 call(s); agent $0.29, judge $0.10, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: fresh-thread-pause (n=1)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 8.7 (8.7 to 8.7, 1 judged) | 0.1699 / 0.1699 |
| without_skill | 1 | 0 | 8/8 | 8.2 (8.2 to 8.2, 1 judged) | 0.1220 / 0.1220 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1699 / 0.1699 | 0.1220 / 0.1220 | +0.0479 | +0.0479 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 29509 / 29509 | 24198 / 24198 | +5311 | +5311 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 3400 / 3400 | 3138 / 3138 | +262 | +262 |
| cache_creation_input_tokens | 30497 / 30497 | 17910 / 17910 | +12587 | +12587 |
| cache_read_input_tokens | 138553 / 138553 | 189713 / 189713 | -51160 | -51160 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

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
