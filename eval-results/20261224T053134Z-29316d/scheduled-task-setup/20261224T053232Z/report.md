# Eval report: scheduled-task-setup

- Timestamp: 20261224T053232Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T053134Z-29316d; started 2026-12-24T05:32:32Z, ended 2026-12-24T05:34:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.43 to 0.43, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.77 over 4 call(s); agent $0.56, judge $0.21, guard $0.00; last agent call $0.27
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.56 at the legacy rate

## Fixture: fresh-thread-change (n=1)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | 9.7 (9.7 to 9.7, 1 judged) | 0.2884 / 0.2884 |
| without_skill | 1 | 0 | 9/9 | 6.3 (6.3 to 6.3, 1 judged) | 0.2736 / 0.2736 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2884 / 0.2884 | 0.2736 / 0.2736 | +0.0148 | +0.0148 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 17526 / 17526 | 46619 / 46619 | -29093 | -29093 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 1767 / 1767 | 3123 / 3123 | -1356 | -1356 |
| cache_creation_input_tokens | 27230 / 27230 | 19440 / 19440 | +7790 | +7790 |
| cache_read_input_tokens | 175774 / 175774 | 277873 / 277873 | -102099 | -102099 |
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
