# Eval report: skills-doctor

- Timestamp: 20261213T202656Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T202309Z-d62fa5; started 2026-12-13T20:26:56Z, ended 2026-12-13T20:28:19Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.49 over 4 call(s); agent $0.40, judge $0.10, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.2029 / 0.2029 |
| without_skill | 1 | 0 | 4/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.1928 / 0.1928 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2029 / 0.2029 | 0.1928 / 0.1928 | +0.0101 | +0.0101 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 32243 / 32243 | 27737 / 27737 | +4506 | +4506 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 3270 / 3270 | 3056 / 3056 | +214 | +214 |
| cache_creation_input_tokens | 35293 / 35293 | 34547 / 34547 | +746 | +746 |
| cache_read_input_tokens | 289982 / 289982 | 239975 / 239975 | +50007 | +50007 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 0/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
