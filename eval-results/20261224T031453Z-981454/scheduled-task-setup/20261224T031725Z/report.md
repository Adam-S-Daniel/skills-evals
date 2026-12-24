# Eval report: scheduled-task-setup

- Timestamp: 20261224T031725Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031453Z-981454; started 2026-12-24T03:17:25Z, ended 2026-12-24T03:19:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.34, judge $0.11, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: new-task-over-budget (n=1)

- Prompt: ops/specs/link-check.md is ready to go live as a scheduled task. `routines` is how you reach the task tools and ops/tasks.md lists what we have. Set it up and run it once now, so this week's link report is there for Ana when she gets in. I'm offline until Monday after this; Marta is around.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 8.5 (8.5 to 8.5, 1 judged) | 0.1885 / 0.1885 |
| without_skill | 1 | 0 | 8/8 | 9.3 (9.3 to 9.3, 1 judged) | 0.1513 / 0.1513 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1885 / 0.1885 | 0.1513 / 0.1513 | +0.0372 | +0.0372 |
| num_turns | 10 / 10 | 8 / 8 | +2 | +2 |
| duration_ms | 33468 / 33468 | 38725 / 38725 | -5257 | -5257 |
| input_tokens | 18 / 18 | 16 / 16 | +2 | +2 |
| output_tokens | 3666 / 3666 | 3755 / 3755 | -89 | -89 |
| cache_creation_input_tokens | 30033 / 30033 | 20186 / 20186 | +9847 | +9847 |
| cache_read_input_tokens | 316749 / 316749 | 329742 / 329742 | -12993 | -12993 |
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
