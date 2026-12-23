# Eval report: ci-job-performance

- Timestamp: 20261223T224037Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T223944Z-49753d; started 2026-12-23T22:40:37Z, ended 2026-12-23T22:43:05Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.31 to 0.31, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.66 over 4 call(s); agent $0.58, judge $0.08, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.65 at the legacy rate

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.3053 / 0.3053 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.2776 / 0.2776 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3053 / 0.3053 | 0.2776 / 0.2776 | +0.0277 | +0.0277 |
| num_turns | 12 / 12 | 8 / 8 | +4 | +4 |
| duration_ms | 68928 / 68928 | 50415 / 50415 | +18513 | +18513 |
| input_tokens | 20 / 20 | 16 / 16 | +4 | +4 |
| output_tokens | 5845 / 5845 | 5094 / 5094 | +751 | +751 |
| cache_creation_input_tokens | 50376 / 50376 | 45693 / 45693 | +4683 | +4683 |
| cache_read_input_tokens | 453237 / 453237 | 373033 / 373033 | +80204 | +80204 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| config-changes-only-parallelism | 1/1 | 1/1 |
