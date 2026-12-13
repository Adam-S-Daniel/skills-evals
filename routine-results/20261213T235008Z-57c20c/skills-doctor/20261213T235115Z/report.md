# Eval report: skills-doctor

- Timestamp: 20261213T235115Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T235008Z-57c20c; started 2026-12-13T23:51:15Z, ended 2026-12-13T23:53:26Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.21 over 4 call(s); agent $0.93, judge $0.28, guard $0.00; last agent call $0.48
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.09); Fable meter 0.03 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.4429 / 0.4429 |
| without_skill | 1 | 0 | 4/5 | 8.3 (8.3 to 8.3, 1 judged) | 0.4835 / 0.4835 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4429 / 0.4429 | 0.4835 / 0.4835 | -0.0406 | -0.0406 |
| num_turns | 6 / 6 | 7 / 7 | -1 | -1 |
| duration_ms | 47732 / 47732 | 56671 / 56671 | -8939 | -8939 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 4995 / 4995 | 6017 / 6017 | -1022 | -1022 |
| cache_creation_input_tokens | 36765 / 36765 | 37978 / 37978 | -1213 | -1213 |
| cache_read_input_tokens | 244159 / 244159 | 296368 / 296368 | -52209 | -52209 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
