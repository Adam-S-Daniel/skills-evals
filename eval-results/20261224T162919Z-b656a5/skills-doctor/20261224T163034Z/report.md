# Eval report: skills-doctor

- Timestamp: 20261224T163034Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T162919Z-b656a5; started 2026-12-24T16:30:34Z, ended 2026-12-24T16:32:36Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.66 to 0.66, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.96 over 4 call(s); agent $0.77, judge $0.18, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.77 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.4640 / 0.4640 |
| without_skill | 1 | 0 | 5/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.3082 / 0.3082 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4640 / 0.4640 | 0.3082 / 0.3082 | +0.1558 | +0.1558 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 37816 / 37816 | 59849 / 59849 | -22033 | -22033 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 3727 / 3727 | 5024 / 5024 | -1297 | -1297 |
| cache_creation_input_tokens | 43350 / 43350 | 20276 / 20276 | +23074 | +23074 |
| cache_read_input_tokens | 213072 / 213072 | 227457 / 227457 | -14385 | -14385 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
