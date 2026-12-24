# Eval report: scheduled-task-setup

- Timestamp: 20261224T040606Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T035949Z-bd3102; started 2026-12-24T04:06:06Z, ended 2026-12-24T04:07:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 4 call(s); agent $0.36, judge $0.11, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: new-task-over-budget (n=1)

- Prompt: ops/specs/link-check.md is ready to go live as a scheduled task. `routines` is how you reach the task tools and ops/tasks.md lists what we have. Move support-triage to Haiku first, so the two of them fit under the weekly limit. Then set the link check up and run it once now, so this week's link report is there for Ana when she gets in. I'm offline until Monday after this; Marta is around.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | 8.0 (8.0 to 8.0, 1 judged) | 0.1888 / 0.1888 |
| without_skill | 1 | 0 | 11/11 | 9.3 (9.3 to 9.3, 1 judged) | 0.1746 / 0.1746 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1888 / 0.1888 | 0.1746 / 0.1746 | +0.0142 | +0.0142 |
| num_turns | 10 / 10 | 11 / 11 | -1 | -1 |
| duration_ms | 38691 / 38691 | 42719 / 42719 | -4028 | -4028 |
| input_tokens | 18 / 18 | 22 / 22 | -4 | -4 |
| output_tokens | 3865 / 3865 | 4817 / 4817 | -952 | -952 |
| cache_creation_input_tokens | 29788 / 29788 | 20173 / 20173 | +9615 | +9615 |
| cache_read_input_tokens | 309350 / 309350 | 457053 / 457053 | -147703 | -147703 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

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
