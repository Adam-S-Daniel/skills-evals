# Eval report: writing-adrs

- Timestamp: 20261223T003545Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261223T003503Z-178c34; started 2026-12-23T00:35:45Z, ended 2026-12-23T00:37:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.24 to 0.24, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.71 over 6 call(s); agent $0.46, judge $0.25, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.06); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: existing-convention (n=3)

- Prompt: Record the retry-policy decision properly.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6.7/7 | 9.2 (9.0 to 9.3, 3 judged) | 0.1533 / 0.4599 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1533 / 0.1509 |
| num_turns | 3 / 3 |
| duration_ms | 16704.7 / 16597 |
| input_tokens | 6 / 6 |
| output_tokens | 1663.3 / 1666 |
| cache_creation_input_tokens | 13255.7 / 12946 |
| cache_read_input_tokens | 69804.3 / 70083 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| adr-0004-house-format-sections-in-order | 3/3 |
| index-gained-a-row-for-0004 | 3/3 |
| retry-sh-links-the-adr | 2/3 |
| readme-index-links-resolve | 3/3 |
| retry-sh-link-resolves | 3/3 |
| exactly-one-new-adr-file | 3/3 |
| nothing-else-touched | 3/3 |
