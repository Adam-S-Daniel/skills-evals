# Eval report: skills-doctor

- Timestamp: 20261224T043434Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T042447Z-de8cb6; started 2026-12-24T04:34:34Z, ended 2026-12-24T04:36:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.06 over 4 call(s); agent $0.87, judge $0.19, guard $0.00; last agent call $0.37
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.87 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.4990 / 0.4990 |
| without_skill | 1 | 0 | 5/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.3744 / 0.3744 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4990 / 0.4990 | 0.3744 / 0.3744 | +0.1247 | +0.1247 |
| num_turns | 7 / 7 | 10 / 10 | -3 | -3 |
| duration_ms | 47016 / 47016 | 72412 / 72412 | -25396 | -25396 |
| input_tokens | 12 / 12 | 16 / 16 | -4 | -4 |
| output_tokens | 4700 / 4700 | 6051 / 6051 | -1351 | -1351 |
| cache_creation_input_tokens | 45312 / 45312 | 23566 / 23566 | +21746 | +21746 |
| cache_read_input_tokens | 212398 / 212398 | 323758 / 323758 | -111360 | -111360 |
| tool_errors | 0 / 0 | 3 / 3 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
