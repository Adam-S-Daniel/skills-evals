# Eval report: skills-doctor

- Timestamp: 20261213T202413Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T202309Z-d62fa5; started 2026-12-13T20:24:13Z, ended 2026-12-13T20:26:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.41 over 4 call(s); agent $1.12, judge $0.29, guard $0.00; last agent call $0.45
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.10); Fable meter 0.04 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.6629 / 0.6629 |
| without_skill | 1 | 0 | 4/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.4536 / 0.4536 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6629 / 0.6629 | 0.4536 / 0.4536 | +0.2093 | +0.2093 |
| num_turns | 12 / 12 | 6 / 6 | +6 | +6 |
| duration_ms | 80876 / 80876 | 54059 / 54059 | +26817 | +26817 |
| input_tokens | 24 / 24 | 12 / 12 | +12 | +12 |
| output_tokens | 7875 / 7875 | 5667 / 5667 | +2208 | +2208 |
| cache_creation_input_tokens | 48740 / 48740 | 36520 / 36520 | +12220 | +12220 |
| cache_read_input_tokens | 576873 / 576873 | 240166 / 240166 | +336707 | +336707 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
