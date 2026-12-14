# Eval report: skills-doctor

- Timestamp: 20261214T004228Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T004118Z-129a6f; started 2026-12-14T00:42:28Z, ended 2026-12-14T00:44:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.34 over 4 call(s); agent $1.12, judge $0.22, guard $0.00; last agent call $0.47
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.03 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 9.7 (9.7 to 9.7, 1 judged) | 0.6538 / 0.6538 |
| without_skill | 1 | 0 | 5/5 | 8.9 (8.9 to 8.9, 1 judged) | 0.4659 / 0.4659 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6538 / 0.6538 | 0.4659 / 0.4659 | +0.1879 | +0.1879 |
| num_turns | 10 / 10 | 8 / 8 | +2 | +2 |
| duration_ms | 67034 / 67034 | 51222 / 51222 | +15812 | +15812 |
| input_tokens | 18 / 18 | 16 / 16 | +2 | +2 |
| output_tokens | 7130 / 7130 | 5115 / 5115 | +2015 | +2015 |
| cache_creation_input_tokens | 52953 / 52953 | 36886 / 36886 | +16067 | +16067 |
| cache_read_input_tokens | 437571 / 437571 | 342131 / 342131 | +95440 | +95440 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
