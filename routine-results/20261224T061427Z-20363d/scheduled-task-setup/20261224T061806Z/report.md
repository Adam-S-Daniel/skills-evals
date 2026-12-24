# Eval report: scheduled-task-setup

- Timestamp: 20261224T061806Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T061427Z-20363d; started 2026-12-24T06:18:06Z, ended 2026-12-24T06:19:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.44 to 0.44, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.73 over 4 call(s); agent $0.52, judge $0.21, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.06); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.52 at the legacy rate

## Fixture: fresh-thread-pause (n=1)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.3158 / 0.3158 |
| without_skill | 1 | 0 | 8/8 | 8.5 (8.5 to 8.5, 1 judged) | 0.2025 / 0.2025 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3158 / 0.3158 | 0.2025 / 0.2025 | +0.1133 | +0.1133 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 22111 / 22111 | 22200 / 22200 | -89 | -89 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2304 / 2304 | 2186 / 2186 | +118 | +118 |
| cache_creation_input_tokens | 30268 / 30268 | 16235 / 16235 | +14033 | +14033 |
| cache_read_input_tokens | 137848 / 137848 | 144571 / 144571 | -6723 | -6723 |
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
