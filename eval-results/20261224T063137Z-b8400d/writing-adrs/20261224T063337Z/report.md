# Eval report: writing-adrs

- Timestamp: 20261224T063337Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T063137Z-b8400d; started 2026-12-24T06:33:37Z, ended 2026-12-24T06:34:32Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.30 over 2 call(s); agent $0.30, judge $0.00, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.30 at the legacy rate

## Fixture: bootstrap (n=1)

- Prompt: Record the retry-policy decision properly.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | skipped: the version with the skill passed more checks (9 of 9 vs 6 of 9) | 0.1683 / 0.1683 |
| without_skill | 1 | 0 | 6/9 | skipped: the version with the skill passed more checks (9 of 9 vs 6 of 9) | 0.1279 / 0.1279 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1683 / 0.1683 | 0.1279 / 0.1279 | +0.0404 | +0.0404 |
| num_turns | 6 / 6 | 3 / 3 | +3 | +3 |
| duration_ms | 26791 / 26791 | 18334 / 18334 | +8457 | +8457 |
| input_tokens | 10 / 10 | 6 / 6 | +4 | +4 |
| output_tokens | 3307 / 3307 | 2106 / 2106 | +1201 | +1201 |
| cache_creation_input_tokens | 30359 / 30359 | 24432 / 24432 | +5927 | +5927 |
| cache_read_input_tokens | 137530 / 137530 | 90626 / 90626 | +46904 | +46904 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| readme-bootstrapped-in-skill-shape | 1/1 | 0/1 |
| index-gained-a-row-for-0001 | 1/1 | 0/1 |
| adr-0001-sections-in-order | 1/1 | 1/1 |
| retry-sh-links-the-adr | 1/1 | 1/1 |
| readme-index-links-resolve | 1/1 | 1/1 |
| retry-sh-link-resolves | 1/1 | 1/1 |
| exactly-one-adr-file | 1/1 | 1/1 |
| nothing-else-touched | 1/1 | 1/1 |
| agents-md-gained-the-pointer | 1/1 | 0/1 |
