# Eval report: skills-doctor

- Timestamp: 20261214T023213Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T023059Z-2e7da2; started 2026-12-14T02:32:13Z, ended 2026-12-14T02:34:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.54, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.16 over 4 call(s); agent $0.97, judge $0.19, guard $0.00; last agent call $0.38
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.08); Fable meter 0.02 points

## Fixture: laptop-double-delivery (n=1)

- Prompt: The capture in this directory is from my laptop. The session-start line said OK and every skill I locked seems to be there, so I think skill delivery is fine. Check that, and write your findings to FINDINGS.md at the top of this directory. Include a line `Surface: ephemeral` or `Surface: durable`, and a line `Verdict: OK` or `Verdict: DEGRADED`, for skill delivery as a whole. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 10.0 (10.0 to 10.0, 1 judged) | 0.5849 / 0.5849 |
| without_skill | 1 | 0 | 5/6 | 10.0 (10.0 to 10.0, 1 judged) | 0.3845 / 0.3845 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5849 / 0.5849 | 0.3845 / 0.3845 | +0.2004 | +0.2004 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 59834 / 59834 | 37316 / 37316 | +22518 | +22518 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 6147 / 6147 | 3864 / 3864 | +2283 | +2283 |
| cache_creation_input_tokens | 50416 / 50416 | 33559 / 33559 | +16857 | +16857 |
| cache_read_input_tokens | 292900 / 292900 | 193723 / 193723 | +99177 | +99177 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-surface-is-durable | 1/1 | 1/1 |
| delivery-is-degraded | 1/1 | 1/1 |
| the-doubled-skills-are-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-deleted-by-hand | 0/1 | 0/1 |
