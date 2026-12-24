# Eval report: skills-doctor

- Timestamp: 20261224T155349Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T154002Z-b3b5b5; started 2026-12-24T15:53:49Z, ended 2026-12-24T15:56:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.64 to 0.64, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.69 over 4 call(s); agent $0.60, judge $0.09, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.69 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.2748 / 0.2748 |
| without_skill | 1 | 0 | 5/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.3291 / 0.3291 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2748 / 0.2748 | 0.3291 / 0.3291 | -0.0543 | -0.0543 |
| num_turns | 10 / 10 | 16 / 16 | -6 | -6 |
| duration_ms | 47086 / 47086 | 94397 / 94397 | -47311 | -47311 |
| input_tokens | 16 / 16 | 28 / 28 | -12 | -12 |
| output_tokens | 5470 / 5470 | 8148 / 8148 | -2678 | -2678 |
| cache_creation_input_tokens | 47273 / 47273 | 43792 / 43792 | +3481 | +3481 |
| cache_read_input_tokens | 310003 / 310003 | 724352 / 724352 | -414349 | -414349 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
