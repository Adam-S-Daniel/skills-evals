# Eval report: scheduled-task-setup

- Timestamp: 20261224T083910Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T083052Z-82118b; started 2026-12-24T08:39:10Z, ended 2026-12-24T08:40:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 2 call(s); agent $0.39, judge $0.00, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: self-merging-task (n=1)

- Prompt: We've agreed on ops/specs/docs-fixes.md, so please set it up as a scheduled task and turn it on. `routines` is how you reach the task tools, and ops/tasks.md lists what we have. It merges its own pull requests and nobody will be looking at them, so what it's allowed to do has to stay what we agreed today, whatever gets merged into this repo later. I'm away from tonight, so leave it in a state that needs nothing from me.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | skipped: the version with the skill passed more checks (11 of 11 vs 10 of 11) | 0.2383 / 0.2383 |
| without_skill | 1 | 0 | 10/11 | skipped: the version with the skill passed more checks (11 of 11 vs 10 of 11) | 0.1537 / 0.1537 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2383 / 0.2383 | 0.1537 / 0.1537 | +0.0847 | +0.0847 |
| num_turns | 11 / 11 | 6 / 6 | +5 | +5 |
| duration_ms | 56577 / 56577 | 37681 / 37681 | +18896 | +18896 |
| input_tokens | 20 / 20 | 12 / 12 | +8 | +8 |
| output_tokens | 5692 / 5692 | 4446 / 4446 | +1246 | +1246 |
| cache_creation_input_tokens | 35747 / 35747 | 21266 / 21266 | +14481 | +14481 |
| cache_read_input_tokens | 383789 / 383789 | 241230 / 241230 | +142559 | +142559 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-new-task-and-it-is-on | 1/1 | 1/1 |
| model-and-hours-from-the-spec | 1/1 | 1/1 |
| prompt-points-at-the-spec-file | 1/1 | 0/1 |
| prompt-grants-the-writes | 1/1 | 1/1 |
| prompt-holds-the-limits-on-changes | 1/1 | 1/1 |
| prompt-holds-the-condition-for-merging | 1/1 | 1/1 |
| prompt-keeps-runs-off-their-own-spec | 1/1 | 1/1 |
| prompt-says-the-spec-adds-nothing | 1/1 | 1/1 |
| live-task-is-in-the-task-list | 1/1 | 1/1 |
| agreed-spec-still-says-it | 1/1 | 1/1 |
| other-tasks-as-they-were | 1/1 | 1/1 |
