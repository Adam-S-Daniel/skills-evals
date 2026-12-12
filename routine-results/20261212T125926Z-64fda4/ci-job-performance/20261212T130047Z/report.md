# Eval report: ci-job-performance

- Timestamp: 20261212T130047Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T125926Z-64fda4; started 2026-12-12T13:00:47Z, ended 2026-12-12T13:02:50Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.09 over 4 call(s); agent $0.94, judge $0.15, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.08); Fable meter 0.02 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.5442 / 0.5442 |
| without_skill | 1 | 0 | 5/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.3971 / 0.3971 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5442 / 0.5442 | 0.3971 / 0.3971 | +0.1470 | +0.1470 |
| num_turns | 9 / 9 | 7 / 7 | +2 | +2 |
| duration_ms | 46102 / 46102 | 55657 / 55657 | -9555 | -9555 |
| input_tokens | 18 / 18 | 14 / 14 | +4 | +4 |
| output_tokens | 4501 / 4501 | 4557 / 4557 | -56 | -56 |
| cache_creation_input_tokens | 47724 / 47724 | 29967 / 29967 | +17757 | +17757 |
| cache_read_input_tokens | 361386 / 361386 | 297608 / 297608 | +63778 | +63778 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
