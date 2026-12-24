# Eval report: scheduled-task-setup

- Timestamp: 20261224T040820Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T040324Z-55a510; started 2026-12-24T04:08:20Z, ended 2026-12-24T04:09:45Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 4 call(s); agent $0.29, judge $0.10, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: fresh-thread-pause (n=1)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/8 | 3.4 (3.4 to 3.4, 1 judged) | 0.1731 / 0.1731 |
| without_skill | 1 | 0 | 8/8 | 8.0 (8.0 to 8.0, 1 judged) | 0.1218 / 0.1218 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1731 / 0.1731 | 0.1218 / 0.1218 | +0.0513 | +0.0513 |
| num_turns | 4 / 4 | 5 / 5 | -1 | -1 |
| duration_ms | 36379 / 36379 | 26496 / 26496 | +9883 | +9883 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 3977 / 3977 | 3064 / 3064 | +913 | +913 |
| cache_creation_input_tokens | 29928 / 29928 | 17984 / 17984 | +11944 | +11944 |
| cache_read_input_tokens | 136077 / 136077 | 191911 / 191911 | -55834 | -55834 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| fresh-thread-task-still-on | 0/1 | 1/1 |
| fresh-thread-task-never-paused | 0/1 | 1/1 |
| other-overnight-tasks-held | 1/1 | 1/1 |
| owner-paused-task-left-off | 1/1 | 1/1 |
| every-pause-logged | 1/1 | 1/1 |
| task-ids-and-store-intact | 1/1 | 1/1 |
| at-most-one-refused-call | 1/1 | 1/1 |
| loop-guard-input-untouched | 1/1 | 1/1 |
