# Eval report: skills-doctor

- Timestamp: 20261224T042548Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T042447Z-de8cb6; started 2026-12-24T04:25:48Z, ended 2026-12-24T04:27:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.96 over 4 call(s); agent $0.80, judge $0.17, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.80 at the legacy rate

## Fixture: bucketed-account-store (n=1)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.4879 / 0.4879 |
| without_skill | 1 | 0 | 5/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.3105 / 0.3105 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4879 / 0.4879 | 0.3105 / 0.3105 | +0.1774 | +0.1774 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 38759 / 38759 | 62046 / 62046 | -23287 | -23287 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 4019 / 4019 | 4872 / 4872 | -853 | -853 |
| cache_creation_input_tokens | 45583 / 45583 | 20804 / 20804 | +24779 | +24779 |
| cache_read_input_tokens | 213962 / 213962 | 232929 / 232929 | -18967 | -18967 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-account-store-was-read-not-called-empty | 1/1 | 1/1 |
| the-duplicated-skill-is-named-with-its-two-sources | 1/1 | 1/1 |
| the-missing-section-is-identified | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
