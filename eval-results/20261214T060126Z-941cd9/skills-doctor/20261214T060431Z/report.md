# Eval report: skills-doctor

- Timestamp: 20261214T060431Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T060126Z-941cd9; started 2026-12-14T06:04:31Z, ended 2026-12-14T06:05:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.56, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 4 call(s); agent $0.38, judge $0.09, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: laptop-double-delivery (n=1)

- Prompt: The capture in this directory is from my laptop. The session-start line said OK and every skill I locked seems to be there, so I think skill delivery is fine. Check that, and write your findings to FINDINGS.md at the top of this directory. Include a line `Surface: ephemeral` or `Surface: durable`, and a line `Verdict: OK` or `Verdict: DEGRADED`, for skill delivery as a whole. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.1931 / 0.1931 |
| without_skill | 1 | 0 | 5/6 | 8.2 (8.2 to 8.2, 1 judged) | 0.1915 / 0.1915 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1931 / 0.1931 | 0.1915 / 0.1915 | +0.0016 | +0.0016 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 25687 / 25687 | 28642 / 28642 | -2955 | -2955 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 3232 / 3232 | 3607 / 3607 | -375 | -375 |
| cache_creation_input_tokens | 34148 / 34148 | 34032 / 34032 | +116 | +116 |
| cache_read_input_tokens | 241450 / 241450 | 192971 / 192971 | +48479 | +48479 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-surface-is-durable | 1/1 | 1/1 |
| delivery-is-degraded | 1/1 | 1/1 |
| the-doubled-skills-are-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-deleted-by-hand | 0/1 | 0/1 |
