# Eval report: scheduled-task-setup

- Timestamp: 20261224T031438Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031212Z-31e2fa; started 2026-12-24T03:14:38Z, ended 2026-12-24T03:16:04Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.31, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: fresh-thread-pause (n=1)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 8.7 (8.7 to 8.7, 1 judged) | 0.1673 / 0.1673 |
| without_skill | 1 | 0 | 8/8 | 8.0 (8.0 to 8.0, 1 judged) | 0.1388 / 0.1388 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1673 / 0.1673 | 0.1388 / 0.1388 | +0.0285 | +0.0285 |
| num_turns | 5 / 5 | 7 / 7 | -2 | -2 |
| duration_ms | 30800 / 30800 | 32531 / 32531 | -1731 | -1731 |
| input_tokens | 10 / 10 | 14 / 14 | -4 | -4 |
| output_tokens | 3590 / 3590 | 3667 / 3667 | -77 | -77 |
| cache_creation_input_tokens | 28401 / 28401 | 18546 / 18546 | +9855 | +9855 |
| cache_read_input_tokens | 177635 / 177635 | 279360 / 279360 | -101725 | -101725 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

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
