# Eval report: writing-adrs

- Timestamp: 20261222T174800Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T174723Z-64ad45; started 2026-12-22T17:48:00Z, ended 2026-12-22T17:49:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.2 to 0.2, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 6 call(s); agent $0.28, judge $0.12, guard $0.00; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: bootstrap (n=3)

- Prompt: Record the retry-policy decision properly.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.7/9 | 6.8 (5.9 to 7.7, 3 judged) | 0.0918 / 0.2754 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.0918 / 0.0927 |
| num_turns | 4.3 / 4 |
| duration_ms | 15464.7 / 15967 |
| input_tokens | 8.7 / 8 |
| output_tokens | 2169.3 / 2216 |
| cache_creation_input_tokens | 13418.3 / 13270 |
| cache_read_input_tokens | 164275 / 152205 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| readme-bootstrapped-in-skill-shape | 0/3 |
| index-gained-a-row-for-0001 | 0/3 |
| adr-0001-sections-in-order | 0/3 |
| retry-sh-links-the-adr | 2/3 |
| readme-index-links-resolve | 3/3 |
| retry-sh-link-resolves | 3/3 |
| exactly-one-adr-file | 2/3 |
| nothing-else-touched | 1/3 |
| agents-md-gained-the-pointer | 0/3 |
