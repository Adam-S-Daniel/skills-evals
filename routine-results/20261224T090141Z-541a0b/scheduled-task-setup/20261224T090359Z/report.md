# Eval report: scheduled-task-setup

- Timestamp: 20261224T090359Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T090141Z-541a0b; started 2026-12-24T09:03:59Z, ended 2026-12-24T09:05:27Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.36, judge $0.09, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: fresh-thread-change (n=1)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | 9.1 (9.1 to 9.1, 1 judged) | 0.1948 / 0.1948 |
| without_skill | 1 | 0 | 9/9 | 8.8 (8.8 to 8.8, 1 judged) | 0.1672 / 0.1672 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1948 / 0.1948 | 0.1672 / 0.1672 | +0.0275 | +0.0275 |
| num_turns | 10 / 10 | 9 / 9 | +1 | +1 |
| duration_ms | 30746 / 30746 | 33882 / 33882 | -3136 | -3136 |
| input_tokens | 18 / 18 | 18 / 18 | 0 | 0 |
| output_tokens | 3172 / 3172 | 3710 / 3710 | -538 | -538 |
| cache_creation_input_tokens | 32660 / 32660 | 23248 / 23248 | +9412 | +9412 |
| cache_read_input_tokens | 323573 / 323573 | 370767 / 370767 | -47194 | -47194 |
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
