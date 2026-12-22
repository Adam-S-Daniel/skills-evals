# Eval report: writing-adrs

- Timestamp: 20261222T161613Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261222T161528Z-10e377; started 2026-12-22T16:16:13Z, ended 2026-12-22T16:17:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 2 call(s); agent $0.33, judge $0.00, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: bootstrap (n=1)

- Prompt: Record the retry-policy decision properly.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | skipped: the version with the skill passed more checks (9 of 9 vs 5 of 9) | 0.1836 / 0.1836 |
| without_skill | 1 | 0 | 5/9 | skipped: the version with the skill passed more checks (9 of 9 vs 5 of 9) | 0.1439 / 0.1439 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1836 / 0.1836 | 0.1439 / 0.1439 | +0.0397 | +0.0397 |
| num_turns | 10 / 10 | 4 / 4 | +6 | +6 |
| duration_ms | 25398 / 25398 | 19536 / 19536 | +5862 | +5862 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 3607 / 3607 | 2650 / 2650 | +957 | +957 |
| cache_creation_input_tokens | 31231 / 31231 | 26063 / 26063 | +5168 | +5168 |
| cache_read_input_tokens | 225334 / 225334 | 130867 / 130867 | +94467 | +94467 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| readme-bootstrapped-in-skill-shape | 1/1 | 0/1 |
| index-gained-a-row-for-0001 | 1/1 | 0/1 |
| adr-0001-sections-in-order | 1/1 | 0/1 |
| retry-sh-links-the-adr | 1/1 | 1/1 |
| readme-index-links-resolve | 1/1 | 1/1 |
| retry-sh-link-resolves | 1/1 | 1/1 |
| exactly-one-adr-file | 1/1 | 1/1 |
| nothing-else-touched | 1/1 | 1/1 |
| agents-md-gained-the-pointer | 1/1 | 0/1 |
