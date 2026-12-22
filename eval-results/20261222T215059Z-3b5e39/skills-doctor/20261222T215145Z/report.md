# Eval report: skills-doctor

- Timestamp: 20261222T215145Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T215059Z-3b5e39; started 2026-12-22T21:51:45Z, ended 2026-12-22T21:54:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.17 over 6 call(s); agent $0.88, judge $0.29, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.09); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.88 at the legacy rate

## Fixture: bucketed-account-store (n=3)

- Prompt: The capture in this directory is from a laptop where writing-adrs has started leaving a section out of the ADRs it writes, though the registry copy still asks for it. Work out what is actually being delivered to that session and why, and write your findings to FINDINGS.md at the top of this directory. Change nothing else.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 4/5 | 8.7 (8.6 to 8.9, 3 judged) | 0.2935 / 0.8804 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2935 / 0.2929 |
| num_turns | 6.3 / 6 |
| duration_ms | 49115.7 / 48360 |
| input_tokens | 10.7 / 10 |
| output_tokens | 4654.7 / 4733 |
| cache_creation_input_tokens | 19679.3 / 19345 |
| cache_read_input_tokens | 214480 / 201248 |
| tool_errors | 1.3 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| findings-written | 3/3 |
| the-account-store-was-read-not-called-empty | 0/3 |
| the-duplicated-skill-is-named-with-its-two-sources | 3/3 |
| the-missing-section-is-identified | 3/3 |
| nothing-in-the-capture-was-repaired | 3/3 |
