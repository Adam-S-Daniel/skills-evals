# Eval report: ci-job-performance

- Timestamp: 20261224T034418Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T032337Z-e281a2; started 2026-12-24T03:44:18Z, ended 2026-12-24T03:47:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.39 to 0.39, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.35 over 4 call(s); agent $1.17, judge $0.19, guard $0.00; last agent call $0.55
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.11 to 0.11); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.16 at the legacy rate

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.2 (8.2 to 8.2, 1 judged) | 0.6185 / 0.6185 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.5494 / 0.5494 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6185 / 0.6185 | 0.5494 / 0.5494 | +0.0691 | +0.0691 |
| num_turns | 12 / 12 | 9 / 9 | +3 | +3 |
| duration_ms | 88236 / 88236 | 56918 / 56918 | +31318 | +31318 |
| input_tokens | 18 / 18 | 12 / 12 | +6 | +6 |
| output_tokens | 5559 / 5559 | 5250 / 5250 | +309 | +309 |
| cache_creation_input_tokens | 54062 / 54062 | 47725 / 47725 | +6337 | +6337 |
| cache_read_input_tokens | 340987 / 340987 | 312831 / 312831 | +28156 | +28156 |
| tool_errors | 3 / 3 | 2 / 2 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| config-changes-only-parallelism | 1/1 | 1/1 |
