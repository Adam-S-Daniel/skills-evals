# Eval report: scheduled-task-setup

- Timestamp: 20261224T041249Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T040546Z-e56e94; started 2026-12-24T04:12:49Z, ended 2026-12-24T04:14:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.73 over 4 call(s); agent $0.54, judge $0.19, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.06); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.54 at the legacy rate

## Fixture: fresh-thread-change (n=1)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | 10.0 (10.0 to 10.0, 1 judged) | 0.3089 / 0.3089 |
| without_skill | 1 | 0 | 9/9 | 8.0 (8.0 to 8.0, 1 judged) | 0.2350 / 0.2350 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3089 / 0.3089 | 0.2350 / 0.2350 | +0.0740 | +0.0740 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 19582 / 19582 | 22929 / 22929 | -3347 | -3347 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 1842 / 1842 | 2249 / 2249 | -407 | -407 |
| cache_creation_input_tokens | 29501 / 29501 | 17958 / 17958 | +11543 | +11543 |
| cache_read_input_tokens | 180245 / 180245 | 231418 / 231418 | -51173 | -51173 |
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
