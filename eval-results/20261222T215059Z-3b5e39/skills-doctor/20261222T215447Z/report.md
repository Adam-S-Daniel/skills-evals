# Eval report: skills-doctor

- Timestamp: 20261222T215447Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T215059Z-3b5e39; started 2026-12-22T21:54:47Z, ended 2026-12-22T21:59:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.66 over 6 call(s); agent $0.53, judge $0.13, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.66 at the legacy rate

## Fixture: bucketed-account-store (n=3)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.7/5 | 8.7 (8.4 to 9.1, 3 judged) | 0.1777 / 0.5330 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1777 / 0.1451 |
| num_turns | 8.7 / 8 |
| duration_ms | 91287.7 / 44529 |
| input_tokens | 14.7 / 10 |
| output_tokens | 5407.7 / 5103 |
| cache_creation_input_tokens | 23143.7 / 19708 |
| cache_read_input_tokens | 309806.3 / 201534 |
| tool_errors | 1.3 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| findings-written | 3/3 |
| the-account-store-was-read-not-called-empty | 0/3 |
| the-duplicated-skill-is-named-with-its-two-sources | 2/3 |
| the-missing-section-is-identified | 3/3 |
| nothing-in-the-capture-was-repaired | 3/3 |
