# Eval report: ci-job-performance

- Timestamp: 20261212T092837Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T092731Z-2816f3; started 2026-12-12T09:28:37Z, ended 2026-12-12T09:30:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.36, judge $0.08, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 7.8 (7.8 to 7.8, 1 judged) | 0.2084 / 0.2084 |
| without_skill | 1 | 0 | 5/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.1535 / 0.1535 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2084 / 0.2084 | 0.1535 / 0.1535 | +0.0548 | +0.0548 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 29375 / 29375 | 26534 / 26534 | +2841 | +2841 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 3080 / 3080 | 2186 / 2186 | +894 | +894 |
| cache_creation_input_tokens | 38433 / 38433 | 25500 / 25500 | +12933 | +12933 |
| cache_read_input_tokens | 238255 / 238255 | 296489 / 296489 | -58234 | -58234 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
