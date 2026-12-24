# Eval report: scheduled-task-setup

- Timestamp: 20261224T001934Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T001834Z-671c2a; started 2026-12-24T00:19:34Z, ended 2026-12-24T00:20:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 4 call(s); agent $0.28, judge $0.10, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.37 at the legacy rate

## Fixture: fresh-thread-pause (n=1)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 7.6 (7.6 to 7.6, 1 judged) | 0.1675 / 0.1675 |
| without_skill | 1 | 0 | 8/8 | 7.7 (7.7 to 7.7, 1 judged) | 0.1086 / 0.1086 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1675 / 0.1675 | 0.1086 / 0.1086 | +0.0589 | +0.0589 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 26312 / 26312 | 23499 / 23499 | +2813 | +2813 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2881 / 2881 | 2518 / 2518 | +363 | +363 |
| cache_creation_input_tokens | 31208 / 31208 | 17164 / 17164 | +14044 | +14044 |
| cache_read_input_tokens | 138271 / 138271 | 147109 / 147109 | -8838 | -8838 |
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
