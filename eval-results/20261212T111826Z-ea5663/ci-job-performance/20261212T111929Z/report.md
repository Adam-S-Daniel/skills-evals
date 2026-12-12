# Eval report: ci-job-performance

- Timestamp: 20261212T111929Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T111826Z-ea5663; started 2026-12-12T11:19:29Z, ended 2026-12-12T11:20:49Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 4 call(s); agent $0.32, judge $0.09, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 7.8 (7.8 to 7.8, 1 judged) | 0.1724 / 0.1724 |
| without_skill | 1 | 0 | 5/5 | 7.2 (7.2 to 7.2, 1 judged) | 0.1451 / 0.1451 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1724 / 0.1724 | 0.1451 / 0.1451 | +0.0273 | +0.0273 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 20774 / 20774 | 30580 / 30580 | -9806 | -9806 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 1874 / 1874 | 2546 / 2546 | -672 | -672 |
| cache_creation_input_tokens | 33754 / 33754 | 22841 / 22841 | +10913 | +10913 |
| cache_read_input_tokens | 185980 / 185980 | 282369 / 282369 | -96389 | -96389 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
