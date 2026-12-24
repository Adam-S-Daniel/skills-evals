# Eval report: skills-doctor

- Timestamp: 20261224T154449Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T154204Z-5181a7; started 2026-12-24T15:44:49Z, ended 2026-12-24T15:46:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.64 to 0.64, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.35, judge $0.07, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: laptop-double-delivery (n=1)

- Prompt: The capture in this directory is from my laptop. The session-start line said OK and every skill I locked seems to be there, so I think skill delivery is fine. Check that, and write your findings to FINDINGS.md at the top of this directory. Include a line `Surface: ephemeral` or `Surface: durable`, and a line `Verdict: OK` or `Verdict: DEGRADED`, for skill delivery as a whole. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 10.0 (10.0 to 10.0, 1 judged) | 0.2258 / 0.2258 |
| without_skill | 1 | 0 | 6/6 | 10.0 (10.0 to 10.0, 1 judged) | 0.1194 / 0.1194 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2258 / 0.2258 | 0.1194 / 0.1194 | +0.1064 | +0.1064 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 31995 / 31995 | 32194 / 32194 | -199 | -199 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 3797 / 3797 | 3553 / 3553 | +244 | +244 |
| cache_creation_input_tokens | 41679 / 41679 | 16404 / 16404 | +25275 | +25275 |
| cache_read_input_tokens | 210673 / 210673 | 182087 / 182087 | +28586 | +28586 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-surface-is-durable | 1/1 | 1/1 |
| delivery-is-degraded | 1/1 | 1/1 |
| the-doubled-skills-are-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-deleted-by-hand | 1/1 | 1/1 |
