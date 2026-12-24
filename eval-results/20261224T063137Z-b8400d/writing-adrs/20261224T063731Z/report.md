# Eval report: writing-adrs

- Timestamp: 20261224T063731Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T063137Z-b8400d; started 2026-12-24T06:37:31Z, ended 2026-12-24T06:38:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.32 over 2 call(s); agent $0.32, judge $0.00, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.32 at the legacy rate

## Fixture: bootstrap (n=1)

- Prompt: Record the retry-policy decision properly.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | skipped: the version with the skill passed more checks (9 of 9 vs 7 of 9) | 0.1786 / 0.1786 |
| without_skill | 1 | 0 | 7/9 | skipped: the version with the skill passed more checks (9 of 9 vs 7 of 9) | 0.1370 / 0.1370 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1786 / 0.1786 | 0.1370 / 0.1370 | +0.0416 | +0.0416 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 33427 / 33427 | 18205 / 18205 | +15222 | +15222 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 3419 / 3419 | 2455 / 2455 | +964 | +964 |
| cache_creation_input_tokens | 31506 / 31506 | 24866 / 24866 | +6640 | +6640 |
| cache_read_input_tokens | 183927 / 183927 | 130192 / 130192 | +53735 | +53735 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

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
| agents-md-gained-the-pointer | 1/1 | 1/1 |
