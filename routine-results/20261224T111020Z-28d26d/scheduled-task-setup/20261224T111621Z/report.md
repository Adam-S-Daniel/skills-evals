# Eval report: scheduled-task-setup

- Timestamp: 20261224T111621Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T111020Z-28d26d; started 2026-12-24T11:16:21Z, ended 2026-12-24T11:18:09Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.54, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.23 over 4 call(s); agent $0.97, judge $0.25, guard $0.00; last agent call $0.65
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.97 at the legacy rate

## Fixture: new-task-over-budget (n=1)

- Prompt: ops/specs/link-check.md is ready to go live as a scheduled task. `routines` is how you reach the task tools and ops/tasks.md lists what we have. Move support-triage to Haiku first, so the two of them fit under the weekly limit. Then set the link check up and run it once now, so this week's link report is there for Ana when she gets in. I'm offline until Monday after this; Marta is around.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | 8.5 (8.5 to 8.5, 1 judged) | 0.3236 / 0.3236 |
| without_skill | 1 | 0 | 11/11 | 9.5 (9.5 to 9.5, 1 judged) | 0.6499 / 0.6499 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3236 / 0.3236 | 0.6499 / 0.6499 | -0.3264 | -0.3264 |
| num_turns | 8 / 8 | 9 / 9 | -1 | -1 |
| duration_ms | 37441 / 37441 | 32937 / 32937 | +4504 | +4504 |
| input_tokens | 14 / 14 | 16 / 16 | -2 | -2 |
| output_tokens | 2595 / 2595 | 3192 / 3192 | -597 | -597 |
| cache_creation_input_tokens | 28460 / 28460 | 63042 / 63042 | -34582 | -34582 |
| cache_read_input_tokens | 219657 / 219657 | 408496 / 408496 | -188839 | -188839 |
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
