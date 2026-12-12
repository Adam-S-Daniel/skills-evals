# Eval report: ci-job-performance

- Timestamp: 20261212T084445Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T084336Z-7f161f; started 2026-12-12T08:44:45Z, ended 2026-12-12T08:45:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 4 call(s); agent $0.32, judge $0.08, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.1896 / 0.1896 |
| without_skill | 1 | 0 | 5/5 | 7.4 (7.4 to 7.4, 1 judged) | 0.1261 / 0.1261 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1896 / 0.1896 | 0.1261 / 0.1261 | +0.0636 | +0.0636 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 23720 / 23720 | 21478 / 21478 | +2242 | +2242 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 2380 / 2380 | 2134 / 2134 | +246 | +246 |
| cache_creation_input_tokens | 35568 / 35568 | 21490 / 21490 | +14078 | +14078 |
| cache_read_input_tokens | 235276 / 235276 | 187364 / 187364 | +47912 | +47912 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
