# Eval report: ci-job-performance

- Timestamp: 20261212T145402Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T144929Z-481b3a; started 2026-12-12T14:54:02Z, ended 2026-12-12T14:55:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 4 call(s); agent $0.33, judge $0.09, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 7.4 (7.4 to 7.4, 1 judged) | 0.1986 / 0.1986 |
| without_skill | 1 | 0 | 5/5 | 5.0 (5.0 to 5.0, 1 judged) | 0.1339 / 0.1339 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1986 / 0.1986 | 0.1339 / 0.1339 | +0.0648 | +0.0648 |
| num_turns | 9 / 9 | 6 / 6 | +3 | +3 |
| duration_ms | 28557 / 28557 | 23072 / 23072 | +5485 | +5485 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 2602 / 2602 | 1997 / 1997 | +605 | +605 |
| cache_creation_input_tokens | 36119 / 36119 | 22520 / 22520 | +13599 | +13599 |
| cache_read_input_tokens | 280920 / 280920 | 237882 / 237882 | +43038 | +43038 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
