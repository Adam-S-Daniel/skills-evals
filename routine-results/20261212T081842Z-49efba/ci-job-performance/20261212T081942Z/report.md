# Eval report: ci-job-performance

- Timestamp: 20261212T081942Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T081842Z-49efba; started 2026-12-12T08:19:42Z, ended 2026-12-12T08:21:05Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 4 call(s); agent $0.33, judge $0.09, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.1882 / 0.1882 |
| without_skill | 1 | 0 | 5/5 | 7.8 (7.8 to 7.8, 1 judged) | 0.1430 / 0.1430 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1882 / 0.1882 | 0.1430 / 0.1430 | +0.0452 | +0.0452 |
| num_turns | 9 / 9 | 6 / 6 | +3 | +3 |
| duration_ms | 30341 / 30341 | 24452 / 24452 | +5889 | +5889 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 2898 / 2898 | 2263 / 2263 | +635 | +635 |
| cache_creation_input_tokens | 33000 / 33000 | 24175 / 24175 | +8825 | +8825 |
| cache_read_input_tokens | 272276 / 272276 | 236760 / 236760 | +35516 | +35516 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
