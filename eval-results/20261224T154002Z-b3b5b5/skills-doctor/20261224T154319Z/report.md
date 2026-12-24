# Eval report: skills-doctor

- Timestamp: 20261224T154319Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T154002Z-b3b5b5; started 2026-12-24T15:43:19Z, ended 2026-12-24T15:47:05Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.64 to 0.64, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.84 over 4 call(s); agent $0.75, judge $0.09, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.84 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.5326 / 0.5326 |
| without_skill | 1 | 0 | 5/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.2197 / 0.2197 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5326 / 0.5326 | 0.2197 / 0.2197 | +0.3129 | +0.3129 |
| num_turns | 21 / 21 | 12 / 12 | +9 | +9 |
| duration_ms | 134387 / 134387 | 71305 / 71305 | +63082 | +63082 |
| input_tokens | 36 / 36 | 18 / 18 | +18 | +18 |
| output_tokens | 12304 / 12304 | 7050 / 7050 | +5254 | +5254 |
| cache_creation_input_tokens | 76487 / 76487 | 27745 / 27745 | +48742 | +48742 |
| cache_read_input_tokens | 1035667 / 1035667 | 381947 / 381947 | +653720 | +653720 |
| tool_errors | 3 / 3 | 2 / 2 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
