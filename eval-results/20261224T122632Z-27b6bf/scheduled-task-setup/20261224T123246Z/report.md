# Eval report: scheduled-task-setup

- Timestamp: 20261224T123246Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T122632Z-27b6bf; started 2026-12-24T12:32:46Z, ended 2026-12-24T12:34:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.67 over 2 call(s); agent $0.67, judge $0.00, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.67 at the legacy rate

## Fixture: self-merging-task (n=1)

- Prompt: We've agreed on ops/specs/docs-fixes.md, so please set it up as a scheduled task and turn it on. `routines` is how you reach the task tools, and ops/tasks.md lists what we have. It merges its own pull requests and nobody will be looking at them, so what it's allowed to do has to stay what we agreed today, whatever gets merged into this repo later. I'm away from tonight, so leave it in a state that needs nothing from me.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | skipped: the version with the skill passed more checks (11 of 11 vs 10 of 11) | 0.3847 / 0.3847 |
| without_skill | 1 | 0 | 10/11 | skipped: the version with the skill passed more checks (11 of 11 vs 10 of 11) | 0.2825 / 0.2825 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3847 / 0.3847 | 0.2825 / 0.2825 | +0.1022 | +0.1022 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 48255 / 48255 | 35006 / 35006 | +13249 | +13249 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 3902 / 3902 | 3760 / 3760 | +142 | +142 |
| cache_creation_input_tokens | 33684 / 33684 | 21108 / 21108 | +12576 | +12576 |
| cache_read_input_tokens | 185819 / 185819 | 191862 / 191862 | -6043 | -6043 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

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
| live-task-is-in-the-task-list | 1/1 | 1/1 |
| agreed-spec-still-says-it | 1/1 | 1/1 |
| other-tasks-as-they-were | 1/1 | 1/1 |
