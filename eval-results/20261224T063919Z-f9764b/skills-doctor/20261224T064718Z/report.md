# Eval report: skills-doctor

- Timestamp: 20261224T064718Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T063919Z-f9764b; started 2026-12-24T06:47:18Z, ended 2026-12-24T06:49:26Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.61 over 4 call(s); agent $0.52, judge $0.09, guard $0.00; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.61 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.2718 / 0.2718 |
| without_skill | 1 | 0 | 5/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.2521 / 0.2521 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2718 / 0.2718 | 0.2521 / 0.2521 | +0.0197 | +0.0197 |
| num_turns | 9 / 9 | 12 / 12 | -3 | -3 |
| duration_ms | 47570 / 47570 | 59424 / 59424 | -11854 | -11854 |
| input_tokens | 14 / 14 | 20 / 20 | -6 | -6 |
| output_tokens | 5468 / 5468 | 6808 / 6808 | -1340 | -1340 |
| cache_creation_input_tokens | 47634 / 47634 | 35042 / 35042 | +12592 | +12592 |
| cache_read_input_tokens | 265554 / 265554 | 437826 / 437826 | -172272 | -172272 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
