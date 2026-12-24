# Eval report: scheduled-task-setup

- Timestamp: 20261224T002049Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T001834Z-671c2a; started 2026-12-24T00:20:49Z, ended 2026-12-24T00:21:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 4 call(s); agent $0.27, judge $0.10, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.37 at the legacy rate

## Fixture: fresh-thread-pause (n=1)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 8.5 (8.5 to 8.5, 1 judged) | 0.1631 / 0.1631 |
| without_skill | 1 | 0 | 8/8 | 8.0 (8.0 to 8.0, 1 judged) | 0.1059 / 0.1059 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1631 / 0.1631 | 0.1059 / 0.1059 | +0.0572 | +0.0572 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 25960 / 25960 | 21639 / 21639 | +4321 | +4321 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2803 / 2803 | 2449 / 2449 | +354 | +354 |
| cache_creation_input_tokens | 29297 / 29297 | 16670 / 16670 | +12627 | +12627 |
| cache_read_input_tokens | 178715 / 178715 | 147232 / 147232 | +31483 | +31483 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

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
