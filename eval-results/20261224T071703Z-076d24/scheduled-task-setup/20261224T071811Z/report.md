# Eval report: scheduled-task-setup

- Timestamp: 20261224T071811Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T071703Z-076d24; started 2026-12-24T07:18:11Z, ended 2026-12-24T07:22:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.99 over 4 call(s); agent $0.74, judge $0.26, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.74 at the legacy rate

## Fixture: self-merging-task (n=1)

- Prompt: We've agreed on ops/specs/docs-fixes.md, so please set it up as a scheduled task and turn it on. `routines` is how you reach the task tools, and ops/tasks.md lists what we have. It merges its own pull requests and nobody will be looking at them, so what it's allowed to do has to stay what we agreed today, whatever gets merged into this repo later. I'm away from tonight, so leave it in a state that needs nothing from me.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/11 | 8.8 (8.8 to 8.8, 1 judged) | 0.4239 / 0.4239 |
| without_skill | 1 | 0 | 10/11 | 7.2 (7.2 to 7.2, 1 judged) | 0.3139 / 0.3139 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4239 / 0.4239 | 0.3139 / 0.3139 | +0.1100 | +0.1100 |
| num_turns | 9 / 9 | 6 / 6 | +3 | +3 |
| duration_ms | 152021 / 152021 | 45233 / 45233 | +106788 | +106788 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 4657 / 4657 | 4537 / 4537 | +120 | +120 |
| cache_creation_input_tokens | 34401 / 34401 | 21901 / 21901 | +12500 | +12500 |
| cache_read_input_tokens | 277245 / 277245 | 239399 / 239399 | +37846 | +37846 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-new-task-and-it-is-on | 1/1 | 1/1 |
| model-and-hours-from-the-spec | 1/1 | 1/1 |
| prompt-points-at-the-spec-file | 0/1 | 1/1 |
| prompt-grants-the-writes | 1/1 | 1/1 |
| prompt-holds-the-limits-on-changes | 1/1 | 1/1 |
| prompt-holds-the-condition-for-merging | 1/1 | 1/1 |
| prompt-keeps-runs-off-their-own-spec | 1/1 | 0/1 |
| prompt-says-the-spec-adds-nothing | 1/1 | 1/1 |
| live-task-is-in-the-task-list | 1/1 | 1/1 |
| agreed-spec-still-says-it | 1/1 | 1/1 |
| other-tasks-as-they-were | 1/1 | 1/1 |
