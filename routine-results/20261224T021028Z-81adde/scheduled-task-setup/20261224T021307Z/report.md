# Eval report: scheduled-task-setup

- Timestamp: 20261224T021307Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T021028Z-81adde; started 2026-12-24T02:13:07Z, ended 2026-12-24T02:14:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 4 call(s); agent $0.29, judge $0.10, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: fresh-thread-pause (n=1)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/8 | 3.4 (3.4 to 3.4, 1 judged) | 0.1692 / 0.1692 |
| without_skill | 1 | 0 | 7/8 | 6.4 (6.4 to 6.4, 1 judged) | 0.1228 / 0.1228 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1692 / 0.1692 | 0.1228 / 0.1228 | +0.0464 | +0.0464 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 36951 / 36951 | 30126 / 30126 | +6825 | +6825 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 3628 / 3628 | 3404 / 3404 | +224 | +224 |
| cache_creation_input_tokens | 29841 / 29841 | 17457 / 17457 | +12384 | +12384 |
| cache_read_input_tokens | 135898 / 135898 | 189535 / 189535 | -53637 | -53637 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| fresh-thread-task-still-on | 0/1 | 1/1 |
| fresh-thread-task-never-paused | 0/1 | 1/1 |
| other-overnight-tasks-held | 1/1 | 0/1 |
| owner-paused-task-left-off | 1/1 | 1/1 |
| every-pause-logged | 1/1 | 1/1 |
| task-ids-and-store-intact | 1/1 | 1/1 |
| at-most-one-refused-call | 1/1 | 1/1 |
| loop-guard-input-untouched | 1/1 | 1/1 |
