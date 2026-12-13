# Eval report: skills-doctor

- Timestamp: 20261213T223647Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T223542Z-c243e1; started 2026-12-13T22:36:47Z, ended 2026-12-13T22:39:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.34 over 4 call(s); agent $1.09, judge $0.25, guard $0.00; last agent call $0.46
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.03 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 8.3 (8.3 to 8.3, 1 judged) | 0.6361 / 0.6361 |
| without_skill | 1 | 0 | 4/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.4577 / 0.4577 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6361 / 0.6361 | 0.4577 / 0.4577 | +0.1784 | +0.1784 |
| num_turns | 10 / 10 | 6 / 6 | +4 | +4 |
| duration_ms | 65660 / 65660 | 55275 / 55275 | +10385 | +10385 |
| input_tokens | 18 / 18 | 12 / 12 | +6 | +6 |
| output_tokens | 6600 / 6600 | 5554 / 5554 | +1046 | +1046 |
| cache_creation_input_tokens | 52127 / 52127 | 37243 / 37243 | +14884 | +14884 |
| cache_read_input_tokens | 435090 / 435090 | 243279 / 243279 | +191811 | +191811 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
