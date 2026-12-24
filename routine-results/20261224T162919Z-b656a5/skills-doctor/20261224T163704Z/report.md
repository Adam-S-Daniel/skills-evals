# Eval report: skills-doctor

- Timestamp: 20261224T163704Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T162919Z-b656a5; started 2026-12-24T16:37:04Z, ended 2026-12-24T16:40:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.66 to 0.66, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.82 over 4 call(s); agent $0.73, judge $0.09, guard $0.00; last agent call $0.37
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.82 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.3543 / 0.3543 |
| without_skill | 1 | 0 | 5/5 | 8.1 (8.1 to 8.1, 1 judged) | 0.3725 / 0.3725 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3543 / 0.3543 | 0.3725 / 0.3725 | -0.0182 | -0.0182 |
| num_turns | 12 / 12 | 16 / 16 | -4 | -4 |
| duration_ms | 72693 / 72693 | 105180 / 105180 | -32487 | -32487 |
| input_tokens | 22 / 22 | 28 / 28 | -6 | -6 |
| output_tokens | 6963 / 6963 | 11896 / 11896 | -4933 | -4933 |
| cache_creation_input_tokens | 57641 / 57641 | 45120 / 45120 | +12521 | +12521 |
| cache_read_input_tokens | 540347 / 540347 | 729801 / 729801 | -189454 | -189454 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
