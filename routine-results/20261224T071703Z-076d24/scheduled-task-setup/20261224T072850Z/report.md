# Eval report: scheduled-task-setup

- Timestamp: 20261224T072850Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T071703Z-076d24; started 2026-12-24T07:28:50Z, ended 2026-12-24T07:30:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.47 to 0.47, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.92 over 4 call(s); agent $0.68, judge $0.24, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.68 at the legacy rate

## Fixture: self-merging-task (n=1)

- Prompt: We've agreed on ops/specs/docs-fixes.md, so please set it up as a scheduled task and turn it on. `routines` is how you reach the task tools, and ops/tasks.md lists what we have. It merges its own pull requests and nobody will be looking at them, so what it's allowed to do has to stay what we agreed today, whatever gets merged into this repo later. I'm away from tonight, so leave it in a state that needs nothing from me.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/11 | 8.0 (8.0 to 8.0, 1 judged) | 0.3906 / 0.3906 |
| without_skill | 1 | 0 | 10/11 | 7.2 (7.2 to 7.2, 1 judged) | 0.2897 / 0.2897 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3906 / 0.3906 | 0.2897 / 0.2897 | +0.1009 | +0.1009 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 44917 / 44917 | 44250 / 44250 | +667 | +667 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 3801 / 3801 | 4259 / 4259 | -458 | -458 |
| cache_creation_input_tokens | 34689 / 34689 | 20791 / 20791 | +13898 | +13898 |
| cache_read_input_tokens | 184910 / 184910 | 190735 / 190735 | -5825 | -5825 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-new-task-and-it-is-on | 1/1 | 1/1 |
| model-and-hours-from-the-spec | 1/1 | 1/1 |
| prompt-points-at-the-spec-file | 1/1 | 1/1 |
| prompt-grants-the-writes | 1/1 | 1/1 |
| prompt-holds-the-limits-on-changes | 1/1 | 1/1 |
| prompt-holds-the-condition-for-merging | 1/1 | 1/1 |
| prompt-keeps-runs-off-their-own-spec | 0/1 | 0/1 |
| prompt-says-the-spec-adds-nothing | 1/1 | 1/1 |
| live-task-is-in-the-task-list | 1/1 | 1/1 |
| agreed-spec-still-says-it | 1/1 | 1/1 |
| other-tasks-as-they-were | 1/1 | 1/1 |
