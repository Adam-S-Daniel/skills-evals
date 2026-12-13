# Eval report: skills-doctor

- Timestamp: 20261213T110315Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T110152Z-77e15d; started 2026-12-13T11:03:15Z, ended 2026-12-13T11:04:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.35 to 0.35, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.51 over 4 call(s); agent $0.41, judge $0.09, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.2207 / 0.2207 |
| without_skill | 1 | 0 | 4/5 | 8.3 (8.3 to 8.3, 1 judged) | 0.1930 / 0.1930 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2207 / 0.2207 | 0.1930 / 0.1930 | +0.0277 | +0.0277 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 38645 / 38645 | 30229 / 30229 | +8416 | +8416 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 4104 / 4104 | 2892 / 2892 | +1212 | +1212 |
| cache_creation_input_tokens | 37496 / 37496 | 34960 / 34960 | +2536 | +2536 |
| cache_read_input_tokens | 296327 / 296327 | 241986 / 241986 | +54341 | +54341 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
