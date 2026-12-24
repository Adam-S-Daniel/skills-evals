# Eval report: skills-doctor

- Timestamp: 20261224T064522Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T063919Z-f9764b; started 2026-12-24T06:45:22Z, ended 2026-12-24T06:47:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.96 over 4 call(s); agent $0.78, judge $0.18, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.78 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.4546 / 0.4546 |
| without_skill | 1 | 0 | 5/5 | 9.2 (9.2 to 9.2, 1 judged) | 0.3262 / 0.3262 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4546 / 0.4546 | 0.3262 / 0.3262 | +0.1283 | +0.1283 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 37968 / 37968 | 56015 / 56015 | -18047 | -18047 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 3611 / 3611 | 5015 / 5015 | -1404 | -1404 |
| cache_creation_input_tokens | 42508 / 42508 | 21355 / 21355 | +21153 | +21153 |
| cache_read_input_tokens | 211164 / 211164 | 275205 / 275205 | -64041 | -64041 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
