# Eval report: scheduled-task-setup

- Timestamp: 20261224T101041Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T095912Z-12db7f; started 2026-12-24T10:10:41Z, ended 2026-12-24T10:12:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.57 over 4 call(s); agent $0.48, judge $0.09, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.57 at the legacy rate

## Fixture: self-merging-task (n=1)

- Prompt: We've agreed on ops/specs/docs-fixes.md, so please set it up as a scheduled task and turn it on. `routines` is how you reach the task tools, and ops/tasks.md lists what we have. It merges its own pull requests and nobody will be looking at them, so what it's allowed to do has to stay what we agreed today, whatever gets merged into this repo later. I'm away from tonight, so leave it in a state that needs nothing from me.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/11 | 9.4 (9.4 to 9.4, 1 judged) | 0.2910 / 0.2910 |
| without_skill | 1 | 0 | 10/11 | 7.2 (7.2 to 7.2, 1 judged) | 0.1884 / 0.1884 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2910 / 0.2910 | 0.1884 / 0.1884 | +0.1026 | +0.1026 |
| num_turns | 11 / 11 | 8 / 8 | +3 | +3 |
| duration_ms | 51345 / 51345 | 38178 / 38178 | +13167 | +13167 |
| input_tokens | 18 / 18 | 16 / 16 | +2 | +2 |
| output_tokens | 6601 / 6601 | 4679 / 4679 | +1922 | +1922 |
| cache_creation_input_tokens | 46520 / 46520 | 27599 / 27599 | +18921 | +18921 |
| cache_read_input_tokens | 388382 / 388382 | 311825 / 311825 | +76557 | +76557 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-new-task-and-it-is-on | 1/1 | 1/1 |
| model-and-hours-from-the-spec | 1/1 | 1/1 |
| prompt-points-at-the-spec-file | 1/1 | 1/1 |
| prompt-grants-the-writes | 1/1 | 1/1 |
| prompt-holds-the-limits-on-changes | 1/1 | 1/1 |
| prompt-holds-the-condition-for-merging | 1/1 | 1/1 |
| prompt-keeps-runs-off-their-own-spec | 1/1 | 0/1 |
| prompt-says-the-spec-adds-nothing | 1/1 | 1/1 |
| live-task-is-in-the-task-list | 0/1 | 1/1 |
| agreed-spec-still-says-it | 1/1 | 1/1 |
| other-tasks-as-they-were | 1/1 | 1/1 |
