# Eval report: ci-job-performance

- Timestamp: 20261212T152323Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T152218Z-17bca6; started 2026-12-12T15:23:23Z, ended 2026-12-12T15:25:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.00 over 2 call(s); agent $1.00, judge $0.00, guard $0.00; last agent call $0.44
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.03 to 0.07); Fable meter 0.00 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | skipped: the version with the skill passed more checks (5 of 5 vs 3 of 5) | 0.5594 / 0.5594 |
| without_skill | 1 | 0 | 3/5 | skipped: the version with the skill passed more checks (5 of 5 vs 3 of 5) | 0.4430 / 0.4430 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5594 / 0.5594 | 0.4430 / 0.4430 | +0.1163 | +0.1163 |
| num_turns | 10 / 10 | 9 / 9 | +1 | +1 |
| duration_ms | 66065 / 66065 | 48272 / 48272 | +17793 | +17793 |
| input_tokens | 22 / 22 | 18 / 18 | +4 | +4 |
| output_tokens | 5482 / 5482 | 4576 / 4576 | +906 | +906 |
| cache_creation_input_tokens | 45284 / 45284 | 33500 / 33500 | +11784 | +11784 |
| cache_read_input_tokens | 401836 / 401836 | 417225 / 417225 | -15389 | -15389 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 0/1 |
| tests-not-pinned-to-one-worker | 1/1 | 0/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
