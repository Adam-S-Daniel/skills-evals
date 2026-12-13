# Eval report: skills-doctor

- Timestamp: 20261213T140236Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T140130Z-3aadb8; started 2026-12-13T14:02:36Z, ended 2026-12-13T14:04:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.54 over 4 call(s); agent $0.43, judge $0.11, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 8.3 (8.3 to 8.3, 1 judged) | 0.2149 / 0.2149 |
| without_skill | 1 | 0 | 4/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.2155 / 0.2155 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2149 / 0.2149 | 0.2155 / 0.2155 | -0.0006 | -0.0006 |
| num_turns | 7 / 7 | 8 / 8 | -1 | -1 |
| duration_ms | 35572 / 35572 | 37355 / 37355 | -1783 | -1783 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 4309 / 4309 | 4039 / 4039 | +270 | +270 |
| cache_creation_input_tokens | 36848 / 36848 | 36454 / 36454 | +394 | +394 |
| cache_read_input_tokens | 243765 / 243765 | 292874 / 292874 | -49109 | -49109 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
