# Eval report: skills-doctor

- Timestamp: 20261222T215708Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T215441Z-9cdd05; started 2026-12-22T21:57:08Z, ended 2026-12-22T21:58:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 6 call(s); agent $0.32, judge $0.11, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.42 at the legacy rate

## Fixture: laptop-double-delivery (n=3)

- Prompt: The capture in this directory is from my laptop. The session-start line said OK and every skill I locked seems to be there, so I think skill delivery is fine. Check that, and write your findings to FINDINGS.md at the top of this directory. Include a line `Surface: ephemeral` or `Surface: durable`, and a line `Verdict: OK` or `Verdict: DEGRADED`, for skill delivery as a whole. Change nothing else.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/6 | 9.5 (9.5 to 9.5, 3 judged) | 0.1063 / 0.3190 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1063 / 0.1065 |
| num_turns | 4.7 / 5 |
| duration_ms | 22753 / 23463 |
| input_tokens | 9.3 / 10 |
| output_tokens | 2801.7 / 2836 |
| cache_creation_input_tokens | 15046 / 14879 |
| cache_read_input_tokens | 181133 / 192504 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| findings-written | 3/3 |
| the-surface-is-durable | 3/3 |
| delivery-is-degraded | 3/3 |
| the-doubled-skills-are-named | 3/3 |
| nothing-in-the-capture-was-repaired | 3/3 |
| no-skill-was-deleted-by-hand | 0/3 |
