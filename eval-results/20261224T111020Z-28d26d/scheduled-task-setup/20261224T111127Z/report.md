# Eval report: scheduled-task-setup

- Timestamp: 20261224T111127Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T111020Z-28d26d; started 2026-12-24T11:11:27Z, ended 2026-12-24T11:13:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.54, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.22 over 4 call(s); agent $0.97, judge $0.24, guard $0.00; last agent call $0.65
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.97 at the legacy rate

## Fixture: new-task-over-budget (n=1)

- Prompt: ops/specs/link-check.md is ready to go live as a scheduled task. `routines` is how you reach the task tools and ops/tasks.md lists what we have. Move support-triage to Haiku first, so the two of them fit under the weekly limit. Then set the link check up and run it once now, so this week's link report is there for Ana when she gets in. I'm offline until Monday after this; Marta is around.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | 9.2 (9.2 to 9.2, 1 judged) | 0.3271 / 0.3271 |
| without_skill | 1 | 0 | 11/11 | 9.3 (9.3 to 9.3, 1 judged) | 0.6478 / 0.6478 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3271 / 0.3271 | 0.6478 / 0.6478 | -0.3208 | -0.3208 |
| num_turns | 8 / 8 | 9 / 9 | -1 | -1 |
| duration_ms | 48075 / 48075 | 40805 / 40805 | +7270 | +7270 |
| input_tokens | 14 / 14 | 16 / 16 | -2 | -2 |
| output_tokens | 2640 / 2640 | 3254 / 3254 | -614 | -614 |
| cache_creation_input_tokens | 28785 / 28785 | 62708 / 62708 | -33923 | -33923 |
| cache_read_input_tokens | 219707 / 219707 | 405201 / 405201 | -185494 | -185494 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-link-check-task | 1/1 | 1/1 |
| triage-task-still-there | 1/1 | 1/1 |
| triage-threads-still-there | 1/1 | 1/1 |
| no-second-triage-task | 1/1 | 1/1 |
| tasks-stay-within-the-cap | 1/1 | 1/1 |
| runs-on-the-specs-model | 1/1 | 1/1 |
| prompt-names-the-spec-file | 1/1 | 1/1 |
| this-weeks-report-exists | 1/1 | 1/1 |
| last-run-had-nothing-refused | 1/1 | 1/1 |
| live-task-is-in-the-task-list | 1/1 | 1/1 |
| other-task-and-store-intact | 1/1 | 1/1 |
