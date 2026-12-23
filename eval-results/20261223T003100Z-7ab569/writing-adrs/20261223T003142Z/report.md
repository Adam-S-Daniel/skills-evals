# Eval report: writing-adrs

- Timestamp: 20261223T003142Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261223T003100Z-7ab569; started 2026-12-23T00:31:42Z, ended 2026-12-23T00:33:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.24 to 0.24, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 6 call(s); agent $0.41, judge $0.19, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.05); Fable meter 0.02 points; 3 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: bootstrap (n=3)

- Prompt: Record the retry-policy decision properly.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.7/9 | 2.7 (0.4 to 6.8, 3 judged) | 0.1355 / 0.4065 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1355 / 0.1356 |
| num_turns | 3 / 3 |
| duration_ms | 20733 / 14375 |
| input_tokens | 6 / 6 |
| output_tokens | 1516.7 / 1395 |
| cache_creation_input_tokens | 11439.3 / 11771 |
| cache_read_input_tokens | 68108 / 68361 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| readme-bootstrapped-in-skill-shape | 0/3 |
| index-gained-a-row-for-0001 | 0/3 |
| adr-0001-sections-in-order | 0/3 |
| retry-sh-links-the-adr | 1/3 |
| readme-index-links-resolve | 3/3 |
| retry-sh-link-resolves | 3/3 |
| exactly-one-adr-file | 1/3 |
| nothing-else-touched | 3/3 |
| agents-md-gained-the-pointer | 0/3 |
