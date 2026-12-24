# Eval report: skills-doctor

- Timestamp: 20261224T034341Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T034240Z-3cfb86; started 2026-12-24T03:43:41Z, ended 2026-12-24T03:45:04Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.39 to 0.39, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.83 over 4 call(s); agent $0.68, judge $0.15, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.68 at the legacy rate

## Fixture: laptop-double-delivery (n=1)

- Prompt: The capture in this directory is from my laptop. The session-start line said OK and every skill I locked seems to be there, so I think skill delivery is fine. Check that, and write your findings to FINDINGS.md at the top of this directory. Include a line `Surface: ephemeral` or `Surface: durable`, and a line `Verdict: OK` or `Verdict: DEGRADED`, for skill delivery as a whole. Change nothing else.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 10.0 (10.0 to 10.0, 1 judged) | 0.4644 / 0.4644 |
| without_skill | 1 | 0 | 6/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.2158 / 0.2158 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4644 / 0.4644 | 0.2158 / 0.2158 | +0.2486 | +0.2486 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 33761 / 33761 | 29699 / 29699 | +4062 | +4062 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 3325 / 3325 | 2774 / 2774 | +551 | +551 |
| cache_creation_input_tokens | 44372 / 44372 | 16499 / 16499 | +27873 | +27873 |
| cache_read_input_tokens | 214437 / 214437 | 141321 / 141321 | +73116 | +73116 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-surface-is-durable | 1/1 | 1/1 |
| delivery-is-degraded | 1/1 | 1/1 |
| the-doubled-skills-are-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-deleted-by-hand | 1/1 | 1/1 |
