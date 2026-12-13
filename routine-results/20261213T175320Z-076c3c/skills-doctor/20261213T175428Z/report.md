# Eval report: skills-doctor

- Timestamp: 20261213T175428Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T175320Z-076c3c; started 2026-12-13T17:54:28Z, ended 2026-12-13T17:56:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.17 over 4 call(s); agent $0.93, judge $0.24, guard $0.00; last agent call $0.44
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.08); Fable meter 0.03 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.4927 / 0.4927 |
| without_skill | 1 | 0 | 4/5 | 8.9 (8.9 to 8.9, 1 judged) | 0.4397 / 0.4397 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4927 / 0.4927 | 0.4397 / 0.4397 | +0.0530 | +0.0530 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 57306 / 57306 | 45790 / 45790 | +11516 | +11516 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 6000 / 6000 | 4795 / 4795 | +1205 | +1205 |
| cache_creation_input_tokens | 39003 / 39003 | 36811 / 36811 | +2192 | +2192 |
| cache_read_input_tokens | 303235 / 303235 | 246507 / 246507 | +56728 | +56728 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
