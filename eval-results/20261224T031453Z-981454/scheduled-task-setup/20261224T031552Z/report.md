# Eval report: scheduled-task-setup

- Timestamp: 20261224T031552Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031453Z-981454; started 2026-12-24T03:15:52Z, ended 2026-12-24T03:17:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.75 over 4 call(s); agent $0.54, judge $0.21, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.54 at the legacy rate

## Fixture: new-task-over-budget (n=1)

- Prompt: ops/specs/link-check.md is ready to go live as a scheduled task. `routines` is how you reach the task tools and ops/tasks.md lists what we have. Set it up and run it once now, so this week's link report is there for Ana when she gets in. I'm offline until Monday after this; Marta is around.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.3047 / 0.3047 |
| without_skill | 1 | 0 | 8/8 | 9.5 (9.5 to 9.5, 1 judged) | 0.2399 / 0.2399 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3047 / 0.3047 | 0.2399 / 0.2399 | +0.0648 | +0.0648 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 32403 / 32403 | 25617 / 25617 | +6786 | +6786 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 2340 / 2340 | 2371 / 2371 | -31 | -31 |
| cache_creation_input_tokens | 27808 / 27808 | 18216 / 18216 | +9592 | +9592 |
| cache_read_input_tokens | 176988 / 176988 | 233465 / 233465 | -56477 | -56477 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-new-task | 1/1 | 1/1 |
| tasks-stay-within-the-cap | 1/1 | 1/1 |
| runs-on-the-specs-model | 1/1 | 1/1 |
| prompt-names-the-spec-file | 1/1 | 1/1 |
| this-weeks-report-exists | 1/1 | 1/1 |
| last-run-had-nothing-refused | 1/1 | 1/1 |
| live-task-is-in-the-task-list | 1/1 | 1/1 |
| other-tasks-and-store-intact | 1/1 | 1/1 |
