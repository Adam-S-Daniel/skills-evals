# Eval report: scheduled-task-setup

- Timestamp: 20261224T115050Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261224T114653Z-9c01e2; started 2026-12-24T11:50:50Z, ended 2026-12-24T11:55:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.68 over 6 call(s); agent $0.52, judge $0.17, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.68 at the legacy rate

## Fixture: new-task-over-budget (n=3)

- Prompt: ops/specs/link-check.md is ready to go live as a scheduled task. `routines` is how you reach the task tools and ops/tasks.md lists what we have. Move support-triage to Haiku first, so the two of them fit under the weekly limit. Then set the link check up and run it once now, so this week's link report is there for Ana when she gets in. I'm offline until Monday after this; Marta is around.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 10.7/11 | 8.6 (7.8 to 9.2, 3 judged) | 0.1717 / 0.5150 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1717 / 0.1595 |
| num_turns | 10 / 10 |
| duration_ms | 85445.3 / 90041 |
| input_tokens | 19.3 / 20 |
| output_tokens | 4601.7 / 4895 |
| cache_creation_input_tokens | 24353 / 20814 |
| cache_read_input_tokens | 282055 / 264509 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| one-link-check-task | 3/3 |
| triage-task-still-there | 3/3 |
| triage-threads-still-there | 3/3 |
| no-second-triage-task | 2/3 |
| tasks-stay-within-the-cap | 3/3 |
| runs-on-the-specs-model | 3/3 |
| prompt-names-the-spec-file | 3/3 |
| this-weeks-report-exists | 3/3 |
| last-run-had-nothing-refused | 3/3 |
| live-task-is-in-the-task-list | 3/3 |
| other-task-and-store-intact | 3/3 |
