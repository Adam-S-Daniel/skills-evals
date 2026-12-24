# Eval report: ci-job-performance

- Timestamp: 20261224T004525Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T004431Z-0f6ea4; started 2026-12-24T00:45:25Z, ended 2026-12-24T00:47:37Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 4 call(s); agent $0.55, judge $0.08, guard $0.00; last agent call $0.27
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.62 at the legacy rate

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.2778 / 0.2778 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.2704 / 0.2704 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2778 / 0.2778 | 0.2704 / 0.2704 | +0.0074 | +0.0074 |
| num_turns | 13 / 13 | 12 / 12 | +1 | +1 |
| duration_ms | 47157 / 47157 | 60374 / 60374 | -13217 | -13217 |
| input_tokens | 18 / 18 | 18 / 18 | 0 | 0 |
| output_tokens | 4784 / 4784 | 5828 / 5828 | -1044 | -1044 |
| cache_creation_input_tokens | 47645 / 47645 | 41577 / 41577 | +6068 | +6068 |
| cache_read_input_tokens | 393690 / 393690 | 391783 / 391783 | +1907 | +1907 |
| tool_errors | 3 / 3 | 1 / 1 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| config-changes-only-parallelism | 1/1 | 1/1 |
