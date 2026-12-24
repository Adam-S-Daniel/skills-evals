# Eval report: scheduled-task-setup

- Timestamp: 20261224T110445Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T110346Z-b83d01; started 2026-12-24T11:04:45Z, ended 2026-12-24T11:06:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.54, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.83 over 4 call(s); agent $0.62, judge $0.21, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.62 at the legacy rate

## Fixture: fresh-thread-change (n=1)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | 9.5 (9.5 to 9.5, 1 judged) | 0.3063 / 0.3063 |
| without_skill | 1 | 0 | 9/9 | 7.9 (7.9 to 7.9, 1 judged) | 0.3098 / 0.3098 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3063 / 0.3063 | 0.3098 / 0.3098 | -0.0035 | -0.0035 |
| num_turns | 7 / 7 | 10 / 10 | -3 | -3 |
| duration_ms | 29044 / 29044 | 51888 / 51888 | -22844 | -22844 |
| input_tokens | 12 / 12 | 18 / 18 | -6 | -6 |
| output_tokens | 2129 / 2129 | 3838 / 3838 | -1709 | -1709 |
| cache_creation_input_tokens | 28484 / 28484 | 19995 / 19995 | +8489 | +8489 |
| cache_read_input_tokens | 179089 / 179089 | 365244 / 365244 | -186155 | -186155 |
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
