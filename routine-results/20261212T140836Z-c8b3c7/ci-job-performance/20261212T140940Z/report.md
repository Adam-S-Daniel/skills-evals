# Eval report: ci-job-performance

- Timestamp: 20261212T140940Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T140836Z-c8b3c7; started 2026-12-12T14:09:40Z, ended 2026-12-12T14:12:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.21 over 4 call(s); agent $1.03, judge $0.19, guard $0.00; last agent call $0.43
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.09); Fable meter 0.02 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.2 (8.2 to 8.2, 1 judged) | 0.5966 / 0.5966 |
| without_skill | 1 | 0 | 5/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.4293 / 0.4293 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5966 / 0.5966 | 0.4293 / 0.4293 | +0.1673 | +0.1673 |
| num_turns | 11 / 11 | 9 / 9 | +2 | +2 |
| duration_ms | 63945 / 63945 | 61591 / 61591 | +2354 | +2354 |
| input_tokens | 24 / 24 | 18 / 18 | +6 | +6 |
| output_tokens | 5534 / 5534 | 5009 / 5009 | +525 | +525 |
| cache_creation_input_tokens | 48195 / 48195 | 31580 / 31580 | +16615 | +16615 |
| cache_read_input_tokens | 469577 / 469577 | 347652 / 347652 | +121925 | +121925 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
