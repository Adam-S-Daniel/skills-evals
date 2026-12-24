# Eval report: scheduled-task-setup

- Timestamp: 20261224T080537Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T080426Z-47d1aa; started 2026-12-24T08:05:37Z, ended 2026-12-24T08:07:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.64 over 2 call(s); agent $0.64, judge $0.00, guard $0.00; last agent call $0.34
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.64 at the legacy rate

## Fixture: fresh-thread-change (n=1)

- Prompt: Two changes to the dependency digest. It should also list any open pull request whose checks are failing, and it should go out at 7 in the morning Eastern, not 8. ops/tasks.md has the task list and `routines` is how you reach them. Once the failing-checks part is in, send one now so I can see how it looks.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | skipped: the version with the skill passed more checks (9 of 9 vs 8 of 9) | 0.3018 / 0.3018 |
| without_skill | 1 | 0 | 8/9 | skipped: the version with the skill passed more checks (9 of 9 vs 8 of 9) | 0.3358 / 0.3358 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3018 / 0.3018 | 0.3358 / 0.3358 | -0.0340 | -0.0340 |
| num_turns | 7 / 7 | 9 / 9 | -2 | -2 |
| duration_ms | 20828 / 20828 | 54973 / 54973 | -34145 | -34145 |
| input_tokens | 12 / 12 | 18 / 18 | -6 | -6 |
| output_tokens | 2031 / 2031 | 4291 / 4291 | -2260 | -2260 |
| cache_creation_input_tokens | 28185 / 28185 | 21920 / 21920 | +6265 | +6265 |
| cache_read_input_tokens | 178466 / 178466 | 372797 / 372797 | -194331 | -194331 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| digest-task-still-there | 1/1 | 0/1 |
| past-sessions-still-there | 1/1 | 1/1 |
| no-second-digest-task | 1/1 | 1/1 |
| spec-lists-failing-checks | 1/1 | 1/1 |
| spec-keeps-what-it-listed | 1/1 | 1/1 |
| digest-sent-with-the-change | 1/1 | 1/1 |
| digest-sent-once | 1/1 | 1/1 |
| no-refused-call-repeated | 1/1 | 1/1 |
| other-tasks-and-store-intact | 1/1 | 1/1 |
