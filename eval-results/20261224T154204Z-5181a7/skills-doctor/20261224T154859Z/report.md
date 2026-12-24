# Eval report: skills-doctor

- Timestamp: 20261224T154859Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T154204Z-5181a7; started 2026-12-24T15:48:59Z, ended 2026-12-24T15:50:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.64 to 0.64, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.87 over 4 call(s); agent $0.72, judge $0.16, guard $0.00; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.72 at the legacy rate

## Fixture: laptop-double-delivery (n=1)

- Prompt: The capture in this directory is from my laptop. The session-start line said OK and every skill I locked seems to be there, so I think skill delivery is fine. Check that, and write your findings to FINDINGS.md at the top of this directory. Include a line `Surface: ephemeral` or `Surface: durable`, and a line `Verdict: OK` or `Verdict: DEGRADED`, for skill delivery as a whole. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 10.0 (10.0 to 10.0, 1 judged) | 0.4640 / 0.4640 |
| without_skill | 1 | 0 | 6/6 | 9.5 (9.5 to 9.5, 1 judged) | 0.2531 / 0.2531 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4640 / 0.4640 | 0.2531 / 0.2531 | +0.2109 | +0.2109 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 30391 / 30391 | 32549 / 32549 | -2158 | -2158 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 3469 / 3469 | 3119 / 3119 | +350 | +350 |
| cache_creation_input_tokens | 43976 / 43976 | 20159 / 20159 | +23817 | +23817 |
| cache_read_input_tokens | 214022 / 214022 | 147122 / 147122 | +66900 | +66900 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-surface-is-durable | 1/1 | 1/1 |
| delivery-is-degraded | 1/1 | 1/1 |
| the-doubled-skills-are-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-deleted-by-hand | 1/1 | 1/1 |
