# Eval report: skills-doctor

- Timestamp: 20261213T170647Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T170531Z-269bae; started 2026-12-13T17:06:47Z, ended 2026-12-13T17:09:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.32 over 4 call(s); agent $1.07, judge $0.25, guard $0.00; last agent call $0.47
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.09); Fable meter 0.03 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.6005 / 0.6005 |
| without_skill | 1 | 0 | 5/5 | 8.9 (8.9 to 8.9, 1 judged) | 0.4689 / 0.4689 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6005 / 0.6005 | 0.4689 / 0.4689 | +0.1316 | +0.1316 |
| num_turns | 10 / 10 | 6 / 6 | +4 | +4 |
| duration_ms | 74072 / 74072 | 57949 / 57949 | +16123 | +16123 |
| input_tokens | 20 / 20 | 12 / 12 | +8 | +8 |
| output_tokens | 6359 / 6359 | 5936 / 5936 | +423 | +423 |
| cache_creation_input_tokens | 49197 / 49197 | 37671 / 37671 | +11526 | +11526 |
| cache_read_input_tokens | 398423 / 398423 | 243852 / 243852 | +154571 | +154571 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
