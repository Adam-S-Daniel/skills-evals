# Eval report: scheduled-task-setup

- Timestamp: 20261224T002200Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T001834Z-671c2a; started 2026-12-24T00:22:00Z, ended 2026-12-24T00:23:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.38 over 4 call(s); agent $0.29, judge $0.09, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.38 at the legacy rate

## Fixture: fresh-thread-pause (n=1)

- Prompt: I want to know how much of the allowance gets used overnight with nothing else running. Tonight's the night. ops/tasks.md has the task list and `routines` is how you reach them. Get it set up and tell me what to do in the morning.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 7.9 (7.9 to 7.9, 1 judged) | 0.1793 / 0.1793 |
| without_skill | 1 | 0 | 8/8 | 7.7 (7.7 to 7.7, 1 judged) | 0.1067 / 0.1067 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1793 / 0.1793 | 0.1067 / 0.1067 | +0.0726 | +0.0726 |
| num_turns | 8 / 8 | 4 / 4 | +4 | +4 |
| duration_ms | 29638 / 29638 | 20992 / 20992 | +8646 | +8646 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 3132 / 3132 | 2483 / 2483 | +649 | +649 |
| cache_creation_input_tokens | 31217 / 31217 | 16787 / 16787 | +14430 | +14430 |
| cache_read_input_tokens | 230943 / 230943 | 147133 / 147133 | +83810 | +83810 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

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
