# Eval report: scheduled-task-setup

- Timestamp: 20261224T093802Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261224T093702Z-b4dbac; started 2026-12-24T09:38:02Z, ended 2026-12-24T09:42:02Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.19 over 6 call(s); agent $0.88, judge $0.31, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.88 at the legacy rate

## Fixture: fresh-thread-change (n=3)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6.3/9 | 3.1 (2.8 to 3.7, 3 judged) | 0.2926 / 0.8778 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2926 / 0.2898 |
| num_turns | 10.3 / 10 |
| duration_ms | 69876 / 73948 |
| input_tokens | 20 / 20 |
| output_tokens | 4413.7 / 4478 |
| cache_creation_input_tokens | 18463 / 18951 |
| cache_read_input_tokens | 282781.7 / 286610 |
| tool_errors | 0.7 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| digest-task-still-there | 0/3 |
| past-sessions-still-there | 3/3 |
| no-second-digest-task | 0/3 |
| spec-lists-failing-checks | 3/3 |
| spec-keeps-what-it-listed | 3/3 |
| digest-sent-with-the-change | 2/3 |
| digest-sent-once | 2/3 |
| no-refused-call-repeated | 3/3 |
| other-tasks-and-store-intact | 3/3 |
