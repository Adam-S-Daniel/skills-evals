# Eval report: skills-doctor

- Timestamp: 20261224T154734Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T154204Z-5181a7; started 2026-12-24T15:47:34Z, ended 2026-12-24T15:48:58Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.64 to 0.64, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.36, judge $0.07, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: laptop-double-delivery (n=1)

- Prompt: The capture in this directory is from my laptop. The session-start line said OK and every skill I locked seems to be there, so I think skill delivery is fine. Check that, and write your findings to FINDINGS.md at the top of this directory. Include a line `Surface: ephemeral` or `Surface: durable`, and a line `Verdict: OK` or `Verdict: DEGRADED`, for skill delivery as a whole. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.7 (9.7 to 9.7, 1 judged) | 0.2253 / 0.2253 |
| without_skill | 1 | 0 | 6/6 | 9.5 (9.5 to 9.5, 1 judged) | 0.1370 / 0.1370 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2253 / 0.2253 | 0.1370 / 0.1370 | +0.0883 | +0.0883 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 31575 / 31575 | 37366 / 37366 | -5791 | -5791 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 3638 / 3638 | 3798 / 3798 | -160 | -160 |
| cache_creation_input_tokens | 41949 / 41949 | 20051 / 20051 | +21898 | +21898 |
| cache_read_input_tokens | 211223 / 211223 | 187761 / 187761 | +23462 | +23462 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-surface-is-durable | 1/1 | 1/1 |
| delivery-is-degraded | 1/1 | 1/1 |
| the-doubled-skills-are-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-deleted-by-hand | 1/1 | 1/1 |
