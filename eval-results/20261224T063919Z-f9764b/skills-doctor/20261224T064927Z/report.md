# Eval report: skills-doctor

- Timestamp: 20261224T064927Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T063919Z-f9764b; started 2026-12-24T06:49:27Z, ended 2026-12-24T06:51:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.04 over 4 call(s); agent $0.82, judge $0.22, guard $0.00; last agent call $0.34
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.82 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.4814 / 0.4814 |
| without_skill | 1 | 0 | 5/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.3418 / 0.3418 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4814 / 0.4814 | 0.3418 / 0.3418 | +0.1396 | +0.1396 |
| num_turns | 7 / 7 | 8 / 8 | -1 | -1 |
| duration_ms | 42411 / 42411 | 77296 / 77296 | -34885 | -34885 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 4259 / 4259 | 5847 / 5847 | -1588 | -1588 |
| cache_creation_input_tokens | 44210 / 44210 | 21271 / 21271 | +22939 | +22939 |
| cache_read_input_tokens | 212396 / 212396 | 273162 / 273162 | -60766 | -60766 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
