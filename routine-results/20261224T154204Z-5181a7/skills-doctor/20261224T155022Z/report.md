# Eval report: skills-doctor

- Timestamp: 20261224T155022Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T154204Z-5181a7; started 2026-12-24T15:50:22Z, ended 2026-12-24T15:51:36Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.64 to 0.64, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.34, judge $0.07, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: laptop-double-delivery (n=1)

- Prompt: The capture in this directory is from my laptop. The session-start line said OK and every skill I locked seems to be there, so I think skill delivery is fine. Check that, and write your findings to FINDINGS.md at the top of this directory. Include a line `Surface: ephemeral` or `Surface: durable`, and a line `Verdict: OK` or `Verdict: DEGRADED`, for skill delivery as a whole. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 10.0 (10.0 to 10.0, 1 judged) | 0.2293 / 0.2293 |
| without_skill | 1 | 0 | 6/6 | 9.5 (9.5 to 9.5, 1 judged) | 0.1152 / 0.1152 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2293 / 0.2293 | 0.1152 / 0.1152 | +0.1141 | +0.1141 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 32522 / 32522 | 26257 / 26257 | +6265 | +6265 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4131 / 4131 | 3047 / 3047 | +1084 | +1084 |
| cache_creation_input_tokens | 41728 / 41728 | 16596 / 16596 | +25132 | +25132 |
| cache_read_input_tokens | 210411 / 210411 | 183491 / 183491 | +26920 | +26920 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-surface-is-durable | 1/1 | 1/1 |
| delivery-is-degraded | 1/1 | 1/1 |
| the-doubled-skills-are-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-deleted-by-hand | 1/1 | 1/1 |
