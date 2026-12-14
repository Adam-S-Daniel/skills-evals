# Eval report: skills-doctor

- Timestamp: 20261214T083626Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T083509Z-e9e197; started 2026-12-14T08:36:26Z, ended 2026-12-14T08:38:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.15 over 4 call(s); agent $0.96, judge $0.19, guard $0.00; last agent call $0.41
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.08); Fable meter 0.02 points

## Fixture: laptop-double-delivery (n=1)

- Prompt: The capture in this directory is from my laptop. The session-start line said OK and every skill I locked seems to be there, so I think skill delivery is fine. Check that, and write your findings to FINDINGS.md at the top of this directory. Include a line `Surface: ephemeral` or `Surface: durable`, and a line `Verdict: OK` or `Verdict: DEGRADED`, for skill delivery as a whole. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 10.0 (10.0 to 10.0, 1 judged) | 0.5470 / 0.5470 |
| without_skill | 1 | 0 | 5/6 | 10.0 (10.0 to 10.0, 1 judged) | 0.4092 / 0.4092 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5470 / 0.5470 | 0.4092 / 0.4092 | +0.1377 | +0.1377 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 50371 / 50371 | 44244 / 44244 | +6127 | +6127 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 5336 / 5336 | 4544 / 4544 | +792 | +792 |
| cache_creation_input_tokens | 49178 / 49178 | 34916 / 34916 | +14262 | +14262 |
| cache_read_input_tokens | 233792 / 233792 | 194979 / 194979 | +38813 | +38813 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-surface-is-durable | 1/1 | 1/1 |
| delivery-is-degraded | 1/1 | 1/1 |
| the-doubled-skills-are-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-deleted-by-hand | 0/1 | 0/1 |
