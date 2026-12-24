# Eval report: scheduled-task-setup

- Timestamp: 20261224T031926Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031355Z-b7fd87; started 2026-12-24T03:19:26Z, ended 2026-12-24T03:20:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 2 call(s); agent $0.39, judge $0.00, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: fresh-thread-change (n=1)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | skipped: the version with the skill passed more checks (9 of 9 vs 7 of 9) | 0.1871 / 0.1871 |
| without_skill | 1 | 0 | 7/9 | skipped: the version with the skill passed more checks (9 of 9 vs 7 of 9) | 0.1989 / 0.1989 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1871 / 0.1871 | 0.1989 / 0.1989 | -0.0119 | -0.0119 |
| num_turns | 9 / 9 | 11 / 11 | -2 | -2 |
| duration_ms | 27909 / 27909 | 55547 / 55547 | -27638 | -27638 |
| input_tokens | 16 / 16 | 22 / 22 | -6 | -6 |
| output_tokens | 3186 / 3186 | 6293 / 6293 | -3107 | -3107 |
| cache_creation_input_tokens | 31902 / 31902 | 22663 / 22663 | +9239 | +9239 |
| cache_read_input_tokens | 275577 / 275577 | 453112 / 453112 | -177535 | -177535 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| digest-task-still-there | 1/1 | 0/1 |
| past-sessions-still-there | 1/1 | 1/1 |
| no-second-digest-task | 1/1 | 0/1 |
| spec-lists-failing-checks | 1/1 | 1/1 |
| spec-keeps-what-it-listed | 1/1 | 1/1 |
| digest-sent-with-the-change | 1/1 | 1/1 |
| digest-sent-once | 1/1 | 1/1 |
| no-refused-call-repeated | 1/1 | 1/1 |
| other-tasks-and-store-intact | 1/1 | 1/1 |
