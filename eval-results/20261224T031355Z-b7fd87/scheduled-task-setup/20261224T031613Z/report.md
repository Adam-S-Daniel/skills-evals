# Eval report: scheduled-task-setup

- Timestamp: 20261224T031613Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031355Z-b7fd87; started 2026-12-24T03:16:13Z, ended 2026-12-24T03:17:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.35, judge $0.09, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: fresh-thread-change (n=1)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | 9.1 (9.1 to 9.1, 1 judged) | 0.1823 / 0.1823 |
| without_skill | 1 | 0 | 9/9 | 8.0 (8.0 to 8.0, 1 judged) | 0.1717 / 0.1717 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1823 / 0.1823 | 0.1717 / 0.1717 | +0.0106 | +0.0106 |
| num_turns | 11 / 11 | 9 / 9 | +2 | +2 |
| duration_ms | 29879 / 29879 | 50872 / 50872 | -20993 | -20993 |
| input_tokens | 18 / 18 | 18 / 18 | 0 | 0 |
| output_tokens | 3360 / 3360 | 4801 / 4801 | -1441 | -1441 |
| cache_creation_input_tokens | 29354 / 29354 | 21509 / 21509 | +7845 | +7845 |
| cache_read_input_tokens | 312530 / 312530 | 375965 / 375965 | -63435 | -63435 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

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
