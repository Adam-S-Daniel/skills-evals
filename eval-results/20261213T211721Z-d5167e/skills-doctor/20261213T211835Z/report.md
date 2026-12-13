# Eval report: skills-doctor

- Timestamp: 20261213T211835Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T211721Z-d5167e; started 2026-12-13T21:18:35Z, ended 2026-12-13T21:20:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.28 over 4 call(s); agent $1.05, judge $0.23, guard $0.00; last agent call $0.47
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.09); Fable meter 0.03 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 9.7 (9.7 to 9.7, 1 judged) | 0.5759 / 0.5759 |
| without_skill | 1 | 0 | 5/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.4691 / 0.4691 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5759 / 0.5759 | 0.4691 / 0.4691 | +0.1068 | +0.1068 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 57012 / 57012 | 59724 / 59724 | -2712 | -2712 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 5927 / 5927 | 6153 / 6153 | -226 | -226 |
| cache_creation_input_tokens | 49344 / 49344 | 37242 / 37242 | +12102 | +12102 |
| cache_read_input_tokens | 312905 / 312905 | 240378 / 240378 | +72527 | +72527 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
