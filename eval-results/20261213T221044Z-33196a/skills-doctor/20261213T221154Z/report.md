# Eval report: skills-doctor

- Timestamp: 20261213T221154Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T221044Z-33196a; started 2026-12-13T22:11:54Z, ended 2026-12-13T22:13:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.13 over 4 call(s); agent $0.90, judge $0.23, guard $0.00; last agent call $0.44
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.08); Fable meter 0.03 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 8.9 (8.9 to 8.9, 1 judged) | 0.4603 / 0.4603 |
| without_skill | 1 | 0 | 4/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.4383 / 0.4383 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4603 / 0.4603 | 0.4383 / 0.4383 | +0.0220 | +0.0220 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 53263 / 53263 | 44845 / 44845 | +8418 | +8418 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 5256 / 5256 | 4619 / 4619 | +637 | +637 |
| cache_creation_input_tokens | 37038 / 37038 | 35927 / 35927 | +1111 | +1111 |
| cache_read_input_tokens | 293894 / 293894 | 292033 / 292033 | +1861 | +1861 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
