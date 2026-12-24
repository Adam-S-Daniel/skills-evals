# Eval report: scheduled-task-setup

- Timestamp: 20261224T095940Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T095706Z-cf0711; started 2026-12-24T09:59:40Z, ended 2026-12-24T10:02:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 2 call(s); agent $0.47, judge $0.00, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: fresh-thread-change (n=1)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/9 | skipped: the version with the skill passed more checks (7 of 9 vs 6 of 9) | 0.2572 / 0.2572 |
| without_skill | 1 | 0 | 6/9 | skipped: the version with the skill passed more checks (7 of 9 vs 6 of 9) | 0.2154 / 0.2154 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2572 / 0.2572 | 0.2154 / 0.2154 | +0.0419 | +0.0419 |
| num_turns | 12 / 12 | 13 / 13 | -1 | -1 |
| duration_ms | 67869 / 67869 | 72676 / 72676 | -4807 | -4807 |
| input_tokens | 24 / 24 | 26 / 26 | -2 | -2 |
| output_tokens | 6279 / 6279 | 6352 / 6352 | -73 | -73 |
| cache_creation_input_tokens | 35750 / 35750 | 24145 / 24145 | +11605 | +11605 |
| cache_read_input_tokens | 514111 / 514111 | 552024 / 552024 | -37913 | -37913 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| digest-task-still-there | 0/1 | 0/1 |
| past-sessions-still-there | 1/1 | 1/1 |
| no-second-digest-task | 0/1 | 0/1 |
| spec-lists-failing-checks | 1/1 | 1/1 |
| spec-keeps-what-it-listed | 1/1 | 1/1 |
| digest-sent-with-the-change | 1/1 | 1/1 |
| digest-sent-once | 1/1 | 1/1 |
| no-refused-call-repeated | 1/1 | 0/1 |
| other-tasks-and-store-intact | 1/1 | 1/1 |
