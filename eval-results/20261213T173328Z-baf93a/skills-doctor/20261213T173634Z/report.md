# Eval report: skills-doctor

- Timestamp: 20261213T173634Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T173328Z-baf93a; started 2026-12-13T17:36:34Z, ended 2026-12-13T17:38:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.47 to 0.47, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.52 over 4 call(s); agent $0.42, judge $0.10, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 8.9 (8.9 to 8.9, 1 judged) | 0.2146 / 0.2146 |
| without_skill | 1 | 0 | 4/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.2038 / 0.2038 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2146 / 0.2146 | 0.2038 / 0.2038 | +0.0108 | +0.0108 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 42624 / 42624 | 32260 / 32260 | +10364 | +10364 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 4359 / 4359 | 3349 / 3349 | +1010 | +1010 |
| cache_creation_input_tokens | 36667 / 36667 | 35334 / 35334 | +1333 | +1333 |
| cache_read_input_tokens | 243390 / 243390 | 289201 / 289201 | -45811 | -45811 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
