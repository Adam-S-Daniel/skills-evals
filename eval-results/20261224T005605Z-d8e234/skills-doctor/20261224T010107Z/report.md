# Eval report: skills-doctor

- Timestamp: 20261224T010107Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T005605Z-d8e234; started 2026-12-24T01:01:07Z, ended 2026-12-24T01:03:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.57 over 4 call(s); agent $0.48, judge $0.09, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.57 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.2821 / 0.2821 |
| without_skill | 1 | 0 | 5/5 | 8.9 (8.9 to 8.9, 1 judged) | 0.2012 / 0.2012 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2821 / 0.2821 | 0.2012 / 0.2012 | +0.0810 | +0.0810 |
| num_turns | 10 / 10 | 8 / 8 | +2 | +2 |
| duration_ms | 48204 / 48204 | 67643 / 67643 | -19439 | -19439 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 6295 / 6295 | 7176 / 7176 | -881 | -881 |
| cache_creation_input_tokens | 47045 / 47045 | 25118 / 25118 | +21927 | +21927 |
| cache_read_input_tokens | 309797 / 309797 | 289021 / 289021 | +20776 | +20776 |
| tool_errors | 0 / 0 | 3 / 3 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
