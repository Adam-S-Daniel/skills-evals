# Eval report: skills-doctor

- Timestamp: 20261224T154112Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T154002Z-b3b5b5; started 2026-12-24T15:41:12Z, ended 2026-12-24T15:43:18Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.64 to 0.64, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.10 over 4 call(s); agent $0.86, judge $0.24, guard $0.00; last agent call $0.37
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.86 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.4941 / 0.4941 |
| without_skill | 1 | 0 | 5/5 | 8.3 (8.3 to 8.3, 1 judged) | 0.3671 / 0.3671 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4941 / 0.4941 | 0.3671 / 0.3671 | +0.1270 | +0.1270 |
| num_turns | 7 / 7 | 9 / 9 | -2 | -2 |
| duration_ms | 37715 / 37715 | 60744 / 60744 | -23029 | -23029 |
| input_tokens | 12 / 12 | 16 / 16 | -4 | -4 |
| output_tokens | 4025 / 4025 | 5641 / 5641 | -1616 | -1616 |
| cache_creation_input_tokens | 46218 / 46218 | 23659 / 23659 | +22559 | +22559 |
| cache_read_input_tokens | 219002 / 219002 | 324788 / 324788 | -105786 | -105786 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
