# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T085443Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T084743Z-54e8d0; started 2026-12-24T08:54:43Z, ended 2026-12-24T08:56:18Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.84 over 4 call(s); agent $0.69, judge $0.15, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.69 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.4117 / 0.4117 |
| without_skill | 1 | 0 | 3/3 | 9.0 (9.0 to 9.0, 1 judged) | 0.2793 / 0.2793 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4117 / 0.4117 | 0.2793 / 0.2793 | +0.1324 | +0.1324 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 38882 / 38882 | 29581 / 29581 | +9301 | +9301 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4322 / 4322 | 3353 / 3353 | +969 | +969 |
| cache_creation_input_tokens | 35776 / 35776 | 22604 / 22604 | +13172 | +13172 |
| cache_read_input_tokens | 195122 / 195122 | 156788 / 156788 | +38334 | +38334 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 0/1 | 1/1 |
