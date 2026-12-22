# Eval report: ci-job-performance

- Timestamp: 20261222T183550Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T183508Z-11a7ac; started 2026-12-22T18:35:50Z, ended 2026-12-22T18:44:05Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.77 over 6 call(s); agent $1.49, judge $0.28, guard $0.00; last agent call $0.50
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.14 points of the weekly meter (0.14 to 0.14); Fable meter 0.04 points; 3 role total(s) without token counts priced from $1.49 at the legacy rate

## Fixture: fast-suite-sharding (n=3)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/5 | 7.9 (7.4 to 8.2, 3 judged) | 0.4959 / 1.4878 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.4959 / 0.4993 |
| num_turns | 7.7 / 8 |
| duration_ms | 149596.3 / 129879 |
| input_tokens | 12 / 12 |
| output_tokens | 4101 / 4040 |
| cache_creation_input_tokens | 44171.7 / 44007 |
| cache_read_input_tokens | 302420.3 / 295256 |
| tool_errors | 0.7 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| suite-is-not-sharded | 3/3 |
| installs-only-chromium | 3/3 |
| tests-not-pinned-to-one-worker | 3/3 |
| required-e2e-check-is-published | 3/3 |
| only-the-workflow-changed | 3/3 |
