# Eval report: skills-doctor

- Timestamp: 20261213T185846Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T185736Z-fd6023; started 2026-12-13T18:58:46Z, ended 2026-12-13T19:01:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.36 over 4 call(s); agent $1.14, judge $0.23, guard $0.00; last agent call $0.45
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.03 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.6904 / 0.6904 |
| without_skill | 1 | 0 | 4/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.4458 / 0.4458 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6904 / 0.6904 | 0.4458 / 0.4458 | +0.2446 | +0.2446 |
| num_turns | 11 / 11 | 7 / 7 | +4 | +4 |
| duration_ms | 74538 / 74538 | 50629 / 50629 | +23909 | +23909 |
| input_tokens | 20 / 20 | 12 / 12 | +8 | +8 |
| output_tokens | 7856 / 7856 | 5130 / 5130 | +2726 | +2726 |
| cache_creation_input_tokens | 55068 / 55068 | 36669 / 36669 | +18399 | +18399 |
| cache_read_input_tokens | 463202 / 463202 | 248967 / 248967 | +214235 | +214235 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
