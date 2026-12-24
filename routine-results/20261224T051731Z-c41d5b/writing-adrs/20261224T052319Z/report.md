# Eval report: writing-adrs

- Timestamp: 20261224T052319Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T051731Z-c41d5b; started 2026-12-24T05:23:19Z, ended 2026-12-24T05:24:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.43 to 0.43, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 2 call(s); agent $0.43, judge $0.00, guard $0.00; last agent call $0.27
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: bootstrap (n=1)

- Prompt: Record the retry-policy decision properly.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | skipped: the version with the skill passed more checks (9 of 9 vs 6 of 9) | 0.1608 / 0.1608 |
| without_skill | 1 | 0 | 6/9 | skipped: the version with the skill passed more checks (9 of 9 vs 6 of 9) | 0.2702 / 0.2702 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1608 / 0.1608 | 0.2702 / 0.2702 | -0.1094 | -0.1094 |
| num_turns | 6 / 6 | 11 / 11 | -5 | -5 |
| duration_ms | 23226 / 23226 | 46692 / 46692 | -23466 | -23466 |
| input_tokens | 10 / 10 | 26 / 26 | -16 | -16 |
| output_tokens | 2695 / 2695 | 5245 / 5245 | -2550 | -2550 |
| cache_creation_input_tokens | 30009 / 30009 | 42730 / 42730 | -12721 | -12721 |
| cache_read_input_tokens | 137859 / 137859 | 468030 / 468030 | -330171 | -330171 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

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
