# Eval report: skills-doctor

- Timestamp: 20261214T001706Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T001600Z-11816e; started 2026-12-14T00:17:06Z, ended 2026-12-14T00:19:36Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.40 over 4 call(s); agent $1.16, judge $0.24, guard $0.00; last agent call $0.51
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.03 points

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 9.7 (9.7 to 9.7, 1 judged) | 0.6501 / 0.6501 |
| without_skill | 1 | 0 | 4/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.5089 / 0.5089 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6501 / 0.6501 | 0.5089 / 0.5089 | +0.1412 | +0.1412 |
| num_turns | 8 / 8 | 9 / 9 | -1 | -1 |
| duration_ms | 67072 / 67072 | 58019 / 58019 | +9053 | +9053 |
| input_tokens | 16 / 16 | 18 / 18 | -2 | -2 |
| output_tokens | 6879 / 6879 | 6105 / 6105 | +774 | +774 |
| cache_creation_input_tokens | 54670 / 54670 | 38468 / 38468 | +16202 | +16202 |
| cache_read_input_tokens | 375439 / 375439 | 394994 / 394994 | -19555 | -19555 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 0/1 | 0/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
