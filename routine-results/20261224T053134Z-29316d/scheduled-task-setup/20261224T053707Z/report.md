# Eval report: scheduled-task-setup

- Timestamp: 20261224T053707Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T053134Z-29316d; started 2026-12-24T05:37:07Z, ended 2026-12-24T05:38:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.43 to 0.43, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.36, judge $0.09, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: fresh-thread-change (n=1)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | 8.3 (8.3 to 8.3, 1 judged) | 0.2061 / 0.2061 |
| without_skill | 1 | 0 | 9/9 | 8.2 (8.2 to 8.2, 1 judged) | 0.1498 / 0.1498 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2061 / 0.2061 | 0.1498 / 0.1498 | +0.0563 | +0.0563 |
| num_turns | 7 / 7 | 11 / 11 | -4 | -4 |
| duration_ms | 34101 / 34101 | 34074 / 34074 | +27 | +27 |
| input_tokens | 14 / 14 | 16 / 16 | -2 | -2 |
| output_tokens | 3830 / 3830 | 4023 / 4023 | -193 | -193 |
| cache_creation_input_tokens | 34861 / 34861 | 19299 / 19299 | +15562 | +15562 |
| cache_read_input_tokens | 283318 / 283318 | 323102 / 323102 | -39784 | -39784 |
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
