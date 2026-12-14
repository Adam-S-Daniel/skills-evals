# Eval report: skills-doctor

- Timestamp: 20261214T043529Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T043406Z-65a228; started 2026-12-14T04:35:29Z, ended 2026-12-14T04:37:28Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.55, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.17 over 4 call(s); agent $0.98, judge $0.20, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.08); Fable meter 0.02 points

## Fixture: laptop-double-delivery (n=1)

- Prompt: The capture in this directory is from my laptop. The session-start line said OK and every skill I locked seems to be there, so I think skill delivery is fine. Check that, and write your findings to FINDINGS.md at the top of this directory. Include a line `Surface: ephemeral` or `Surface: durable`, and a line `Verdict: OK` or `Verdict: DEGRADED`, for skill delivery as a whole. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 10.0 (10.0 to 10.0, 1 judged) | 0.5769 / 0.5769 |
| without_skill | 1 | 0 | 5/6 | 9.5 (9.5 to 9.5, 1 judged) | 0.4012 / 0.4012 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5769 / 0.5769 | 0.4012 / 0.4012 | +0.1757 | +0.1757 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 57465 / 57465 | 45285 / 45285 | +12180 | +12180 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 6013 / 6013 | 4439 / 4439 | +1574 | +1574 |
| cache_creation_input_tokens | 50124 / 50124 | 34198 / 34198 | +15926 | +15926 |
| cache_read_input_tokens | 277922 / 277922 | 194103 / 194103 | +83819 | +83819 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-surface-is-durable | 1/1 | 1/1 |
| delivery-is-degraded | 1/1 | 1/1 |
| the-doubled-skills-are-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-deleted-by-hand | 0/1 | 0/1 |
