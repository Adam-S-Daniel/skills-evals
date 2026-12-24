# Eval report: scheduled-task-setup

- Timestamp: 20261224T041057Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T040805Z-85ed4b; started 2026-12-24T04:10:57Z, ended 2026-12-24T04:13:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 4 call(s); agent $0.39, judge $0.11, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: new-task-over-budget (n=1)

- Prompt: ops/specs/link-check.md is ready to go live as a scheduled task. `routines` is how you reach the task tools and ops/tasks.md lists what we have. Move support-triage to Haiku first, so the two of them fit under the weekly limit. Then set the link check up and run it once now, so this week's link report is there for Ana when she gets in. I'm offline until Monday after this; Marta is around.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | 8.0 (8.0 to 8.0, 1 judged) | 0.2247 / 0.2247 |
| without_skill | 1 | 0 | 11/11 | 9.5 (9.5 to 9.5, 1 judged) | 0.1636 / 0.1636 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2247 / 0.2247 | 0.1636 / 0.1636 | +0.0611 | +0.0611 |
| num_turns | 13 / 13 | 9 / 9 | +4 | +4 |
| duration_ms | 85819 / 85819 | 37066 / 37066 | +48753 | +48753 |
| input_tokens | 24 / 24 | 18 / 18 | +6 | +6 |
| output_tokens | 4778 / 4778 | 4511 / 4511 | +267 | +267 |
| cache_creation_input_tokens | 32808 / 32808 | 20179 / 20179 | +12629 | +12629 |
| cache_read_input_tokens | 456498 / 456498 | 377209 / 377209 | +79289 | +79289 |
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
