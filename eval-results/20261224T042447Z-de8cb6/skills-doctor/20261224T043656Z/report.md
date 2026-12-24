# Eval report: skills-doctor

- Timestamp: 20261224T043656Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T042447Z-de8cb6; started 2026-12-24T04:36:56Z, ended 2026-12-24T04:38:45Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.35, judge $0.09, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.1935 / 0.1935 |
| without_skill | 1 | 0 | 5/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.1556 / 0.1556 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1935 / 0.1935 | 0.1556 / 0.1556 | +0.0379 | +0.0379 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 41494 / 41494 | 48057 / 48057 | -6563 | -6563 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 5051 / 5051 | 5087 / 5087 | -36 | -36 |
| cache_creation_input_tokens | 31296 / 31296 | 21442 / 21442 | +9854 | +9854 |
| cache_read_input_tokens | 177430 / 177430 | 188939 / 188939 | -11509 | -11509 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
