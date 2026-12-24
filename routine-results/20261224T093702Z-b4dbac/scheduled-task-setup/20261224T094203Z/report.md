# Eval report: scheduled-task-setup

- Timestamp: 20261224T094203Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261224T093702Z-b4dbac; started 2026-12-24T09:42:03Z, ended 2026-12-24T09:45:28Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 6 call(s); agent $0.46, judge $0.14, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.60 at the legacy rate

## Fixture: fresh-thread-change (n=3)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 8.3/9 | 6.9 (3.5 to 8.6, 3 judged) | 0.1548 / 0.4644 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1548 / 0.1581 |
| num_turns | 9.7 / 9 |
| duration_ms | 57147 / 37007 |
| input_tokens | 19.3 / 18 |
| output_tokens | 4605 / 4440 |
| cache_creation_input_tokens | 19977.3 / 19455 |
| cache_read_input_tokens | 288052.3 / 274177 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| digest-task-still-there | 2/3 |
| past-sessions-still-there | 3/3 |
| no-second-digest-task | 2/3 |
| spec-lists-failing-checks | 3/3 |
| spec-keeps-what-it-listed | 3/3 |
| digest-sent-with-the-change | 3/3 |
| digest-sent-once | 3/3 |
| no-refused-call-repeated | 3/3 |
| other-tasks-and-store-intact | 3/3 |
