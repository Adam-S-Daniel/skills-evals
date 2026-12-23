# Eval report: skills-doctor

- Timestamp: 20261223T143941Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T143848Z-621102; started 2026-12-23T14:39:41Z, ended 2026-12-23T14:42:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.73 over 4 call(s); agent $0.64, judge $0.09, guard $0.00; last agent call $0.43
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.73 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.2084 / 0.2084 |
| without_skill | 1 | 0 | 5/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.4324 / 0.4324 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2084 / 0.2084 | 0.4324 / 0.4324 | -0.2240 | -0.2240 |
| num_turns | 6 / 6 | 14 / 14 | -8 | -8 |
| duration_ms | 44526 / 44526 | 121399 / 121399 | -76873 | -76873 |
| input_tokens | 12 / 12 | 26 / 26 | -14 | -14 |
| output_tokens | 5780 / 5780 | 13935 / 13935 | -8155 | -8155 |
| cache_creation_input_tokens | 32120 / 32120 | 57576 / 57576 | -25456 | -25456 |
| cache_read_input_tokens | 221157 / 221157 | 627180 / 627180 | -406023 | -406023 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
