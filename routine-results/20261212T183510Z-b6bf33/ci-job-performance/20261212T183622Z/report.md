# Eval report: ci-job-performance

- Timestamp: 20261212T183622Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T183510Z-b6bf33; started 2026-12-12T18:36:22Z, ended 2026-12-12T18:39:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.24 to 0.25, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.16 over 4 call(s); agent $0.98, judge $0.17, guard $0.00; last agent call $0.45
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.09); Fable meter 0.02 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 6.2 (6.2 to 6.2, 1 judged) | 0.5374 / 0.5374 |
| without_skill | 1 | 0 | 5/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.4461 / 0.4461 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5374 / 0.5374 | 0.4461 / 0.4461 | +0.0913 | +0.0913 |
| num_turns | 9 / 9 | 9 / 9 | 0 | 0 |
| duration_ms | 74419 / 74419 | 73402 / 73402 | +1017 | +1017 |
| input_tokens | 18 / 18 | 18 / 18 | 0 | 0 |
| output_tokens | 5722 / 5722 | 6245 / 6245 | -523 | -523 |
| cache_creation_input_tokens | 44361 / 44361 | 30692 / 30692 | +13669 | +13669 |
| cache_read_input_tokens | 297582 / 297582 | 344794 / 344794 | -47212 | -47212 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 0/1 | 1/1 |
