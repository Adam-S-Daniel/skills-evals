# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261222T205210Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T204919Z-a07539; started 2026-12-22T20:52:10Z, ended 2026-12-22T20:53:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 6 call(s); agent $0.31, judge $0.10, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.40 at the legacy rate

## Fixture: paths-required (n=3)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/3 | 9.6 (9.0 to 10.0, 3 judged) | 0.1021 / 0.3062 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1021 / 0.1036 |
| num_turns | 5 / 5 |
| duration_ms | 22844 / 23152 |
| input_tokens | 10 / 10 |
| output_tokens | 2698.3 / 2621 |
| cache_creation_input_tokens | 13976.3 / 14075 |
| cache_read_input_tokens | 191557.7 / 191477 |
| tool_errors | 0.7 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| no-paths-filter | 3/3 |
| still-gated | 3/3 |
| site-untouched | 3/3 |
