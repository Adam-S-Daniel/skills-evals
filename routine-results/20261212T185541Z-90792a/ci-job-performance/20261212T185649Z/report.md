# Eval report: ci-job-performance

- Timestamp: 20261212T185649Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T185541Z-90792a; started 2026-12-12T18:56:49Z, ended 2026-12-12T18:59:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.25 to 0.25, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.21 over 4 call(s); agent $1.02, judge $0.19, guard $0.00; last agent call $0.46
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.09); Fable meter 0.03 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.4 (8.4 to 8.4, 1 judged) | 0.5642 / 0.5642 |
| without_skill | 1 | 0 | 5/5 | 7.8 (7.8 to 7.8, 1 judged) | 0.4563 / 0.4563 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5642 / 0.5642 | 0.4563 / 0.4563 | +0.1079 | +0.1079 |
| num_turns | 11 / 11 | 8 / 8 | +3 | +3 |
| duration_ms | 62514 / 62514 | 56236 / 56236 | +6278 | +6278 |
| input_tokens | 24 / 24 | 16 / 16 | +8 | +8 |
| output_tokens | 5115 / 5115 | 4640 / 4640 | +475 | +475 |
| cache_creation_input_tokens | 45598 / 45598 | 36310 / 36310 | +9288 | +9288 |
| cache_read_input_tokens | 453242 / 453242 | 333130 / 333130 | +120112 | +120112 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
