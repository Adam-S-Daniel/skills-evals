# Eval report: skills-doctor

- Timestamp: 20261213T214940Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T214830Z-37f427; started 2026-12-13T21:49:40Z, ended 2026-12-13T21:51:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.19 over 4 call(s); agent $0.95, judge $0.24, guard $0.00; last agent call $0.48
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.09); Fable meter 0.03 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.4708 / 0.4708 |
| without_skill | 1 | 0 | 4/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.4760 / 0.4760 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4708 / 0.4708 | 0.4760 / 0.4760 | -0.0052 | -0.0052 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 52096 / 52096 | 55485 / 55485 | -3389 | -3389 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 5450 / 5450 | 6089 / 6089 | -639 | -639 |
| cache_creation_input_tokens | 37746 / 37746 | 38104 / 38104 | -358 | -358 |
| cache_read_input_tokens | 298773 / 298773 | 246597 / 246597 | +52176 | +52176 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
