# Eval report: skills-doctor

- Timestamp: 20261223T193934Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T193840Z-a0cc14; started 2026-12-23T19:39:34Z, ended 2026-12-23T19:43:18Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.77 over 4 call(s); agent $0.69, judge $0.09, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.77 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 8.9 (8.9 to 8.9, 1 judged) | 0.5411 / 0.5411 |
| without_skill | 1 | 0 | 5/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.1452 / 0.1452 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5411 / 0.5411 | 0.1452 / 0.1452 | +0.3959 | +0.3959 |
| num_turns | 19 / 19 | 6 / 6 | +13 | +13 |
| duration_ms | 157405 / 157405 | 43335 / 43335 | +114070 | +114070 |
| input_tokens | 34 / 34 | 10 / 10 | +24 | +24 |
| output_tokens | 16443 / 16443 | 4962 / 4962 | +11481 | +11481 |
| cache_creation_input_tokens | 69116 / 69116 | 19275 / 19275 | +49841 | +49841 |
| cache_read_input_tokens | 1001356 / 1001356 | 184923 / 184923 | +816433 | +816433 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 0/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
