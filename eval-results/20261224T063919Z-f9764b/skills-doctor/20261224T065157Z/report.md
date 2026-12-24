# Eval report: skills-doctor

- Timestamp: 20261224T065157Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T063919Z-f9764b; started 2026-12-24T06:51:57Z, ended 2026-12-24T06:54:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.66 over 4 call(s); agent $0.57, judge $0.08, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.66 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.2 (9.2 to 9.2, 1 judged) | 0.2658 / 0.2658 |
| without_skill | 1 | 0 | 5/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.3084 / 0.3084 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2658 / 0.2658 | 0.3084 / 0.3084 | -0.0427 | -0.0427 |
| num_turns | 10 / 10 | 13 / 13 | -3 | -3 |
| duration_ms | 49055 / 49055 | 79668 / 79668 | -30613 | -30613 |
| input_tokens | 16 / 16 | 22 / 22 | -6 | -6 |
| output_tokens | 5096 / 5096 | 8784 / 8784 | -3688 | -3688 |
| cache_creation_input_tokens | 45956 / 45956 | 41991 / 41991 | +3965 | +3965 |
| cache_read_input_tokens | 309355 / 309355 | 525607 / 525607 | -216252 | -216252 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
