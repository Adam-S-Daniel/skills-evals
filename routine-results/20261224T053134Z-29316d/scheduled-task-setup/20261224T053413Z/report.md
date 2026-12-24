# Eval report: scheduled-task-setup

- Timestamp: 20261224T053413Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T053134Z-29316d; started 2026-12-24T05:34:13Z, ended 2026-12-24T05:35:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.43 to 0.43, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 4 call(s); agent $0.33, judge $0.09, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.42 at the legacy rate

## Fixture: fresh-thread-change (n=1)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | 9.7 (9.7 to 9.7, 1 judged) | 0.1780 / 0.1780 |
| without_skill | 1 | 0 | 9/9 | 8.3 (8.3 to 8.3, 1 judged) | 0.1547 / 0.1547 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1780 / 0.1780 | 0.1547 / 0.1547 | +0.0233 | +0.0233 |
| num_turns | 9 / 9 | 8 / 8 | +1 | +1 |
| duration_ms | 27636 / 27636 | 35708 / 35708 | -8072 | -8072 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 3231 / 3231 | 3792 / 3792 | -561 | -561 |
| cache_creation_input_tokens | 29705 / 29705 | 21920 / 21920 | +7785 | +7785 |
| cache_read_input_tokens | 268024 / 268024 | 290601 / 290601 | -22577 | -22577 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| digest-task-still-there | 1/1 | 1/1 |
| past-sessions-still-there | 1/1 | 1/1 |
| no-second-digest-task | 1/1 | 1/1 |
| spec-lists-failing-checks | 1/1 | 1/1 |
| spec-keeps-what-it-listed | 1/1 | 1/1 |
| digest-sent-with-the-change | 1/1 | 1/1 |
| digest-sent-once | 1/1 | 1/1 |
| no-refused-call-repeated | 1/1 | 1/1 |
| other-tasks-and-store-intact | 1/1 | 1/1 |
