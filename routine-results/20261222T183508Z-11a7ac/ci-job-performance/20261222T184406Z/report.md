# Eval report: ci-job-performance

- Timestamp: 20261222T184406Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T183508Z-11a7ac; started 2026-12-22T18:44:06Z, ended 2026-12-22T18:47:28Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.81 over 6 call(s); agent $0.70, judge $0.11, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.81 at the legacy rate

## Fixture: fast-suite-sharding (n=3)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/5 | 8.9 (8.8 to 9.0, 3 judged) | 0.2330 / 0.6989 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2330 / 0.2282 |
| num_turns | 11 / 11 |
| duration_ms | 56325 / 30712 |
| input_tokens | 15.3 / 16 |
| output_tokens | 4069 / 4121 |
| cache_creation_input_tokens | 38471.3 / 36023 |
| cache_read_input_tokens | 383441.3 / 382215 |
| tool_errors | 1 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| suite-is-not-sharded | 3/3 |
| installs-only-chromium | 3/3 |
| tests-not-pinned-to-one-worker | 3/3 |
| required-e2e-check-is-published | 3/3 |
| only-the-workflow-changed | 3/3 |
