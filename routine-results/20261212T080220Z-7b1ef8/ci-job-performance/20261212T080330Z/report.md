# Eval report: ci-job-performance

- Timestamp: 20261212T080330Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T080220Z-7b1ef8; started 2026-12-12T08:03:30Z, ended 2026-12-12T08:04:45Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 4 call(s); agent $0.32, judge $0.08, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.1810 / 0.1810 |
| without_skill | 1 | 0 | 5/5 | 7.2 (7.2 to 7.2, 1 judged) | 0.1371 / 0.1371 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1810 / 0.1810 | 0.1371 / 0.1371 | +0.0440 | +0.0440 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 24503 / 24503 | 22740 / 22740 | +1763 | +1763 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 2158 / 2158 | 2154 / 2154 | +4 | +4 |
| cache_creation_input_tokens | 34033 / 34033 | 22949 / 22949 | +11084 | +11084 |
| cache_read_input_tokens | 232849 / 232849 | 237067 / 237067 | -4218 | -4218 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
