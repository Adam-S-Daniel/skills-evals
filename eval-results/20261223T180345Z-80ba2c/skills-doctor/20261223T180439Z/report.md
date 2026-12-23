# Eval report: skills-doctor

- Timestamp: 20261223T180439Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T180345Z-80ba2c; started 2026-12-23T18:04:39Z, ended 2026-12-23T18:07:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.57 over 4 call(s); agent $0.48, judge $0.09, guard $0.00; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.57 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.2684 / 0.2684 |
| without_skill | 1 | 0 | 5/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.2122 / 0.2122 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2684 / 0.2684 | 0.2122 / 0.2122 | +0.0562 | +0.0562 |
| num_turns | 10 / 10 | 12 / 12 | -2 | -2 |
| duration_ms | 50357 / 50357 | 70743 / 70743 | -20386 | -20386 |
| input_tokens | 14 / 14 | 18 / 18 | -4 | -4 |
| output_tokens | 5974 / 5974 | 7338 / 7338 | -1364 | -1364 |
| cache_creation_input_tokens | 45962 / 45962 | 25253 / 25253 | +20709 | +20709 |
| cache_read_input_tokens | 248077 / 248077 | 377716 / 377716 | -129639 | -129639 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
