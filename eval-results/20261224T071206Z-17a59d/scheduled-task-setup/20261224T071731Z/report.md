# Eval report: scheduled-task-setup

- Timestamp: 20261224T071731Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T071206Z-17a59d; started 2026-12-24T07:17:31Z, ended 2026-12-24T07:20:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 2 call(s); agent $0.48, judge $0.00, guard $0.00; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: fresh-thread-change (n=1)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/9 | skipped: the version with the skill passed more checks (7 of 9 vs 6 of 9) | 0.2739 / 0.2739 |
| without_skill | 1 | 0 | 6/9 | skipped: the version with the skill passed more checks (7 of 9 vs 6 of 9) | 0.2061 / 0.2061 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2739 / 0.2739 | 0.2061 / 0.2061 | +0.0678 | +0.0678 |
| num_turns | 12 / 12 | 12 / 12 | 0 | 0 |
| duration_ms | 73348 / 73348 | 121821 / 121821 | -48473 | -48473 |
| input_tokens | 24 / 24 | 24 / 24 | 0 | 0 |
| output_tokens | 7553 / 7553 | 6767 / 6767 | +786 | +786 |
| cache_creation_input_tokens | 36802 / 36802 | 22082 / 22082 | +14720 | +14720 |
| cache_read_input_tokens | 510901 / 510901 | 500063 / 500063 | +10838 | +10838 |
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
