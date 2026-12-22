# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261222T205004Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T204919Z-a07539; started 2026-12-22T20:50:04Z, ended 2026-12-22T20:52:09Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.83 over 6 call(s); agent $0.64, judge $0.19, guard $0.00; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.02 points; 3 role total(s) without token counts priced from $0.64 at the legacy rate

## Fixture: paths-required (n=3)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/3 | 9.4 (9.0 to 10.0, 3 judged) | 0.2135 / 0.6405 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2135 / 0.2203 |
| num_turns | 4.7 / 5 |
| duration_ms | 32109 / 35023 |
| input_tokens | 9.3 / 10 |
| output_tokens | 2869.3 / 2921 |
| cache_creation_input_tokens | 15073.7 / 15437 |
| cache_read_input_tokens | 177427 / 191762 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| no-paths-filter | 3/3 |
| still-gated | 3/3 |
| site-untouched | 3/3 |
