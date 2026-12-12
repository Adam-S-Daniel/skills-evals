# Eval report: ci-job-performance

- Timestamp: 20261212T210234Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T210124Z-38a698; started 2026-12-12T21:02:34Z, ended 2026-12-12T21:05:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.46 over 4 call(s); agent $1.26, judge $0.20, guard $0.00; last agent call $0.58
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.11); Fable meter 0.03 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 6.8 (6.8 to 6.8, 1 judged) | 0.6756 / 0.6756 |
| without_skill | 1 | 0 | 5/5 | 8.2 (8.2 to 8.2, 1 judged) | 0.5842 / 0.5842 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6756 / 0.6756 | 0.5842 / 0.5842 | +0.0914 | +0.0914 |
| num_turns | 12 / 12 | 9 / 9 | +3 | +3 |
| duration_ms | 80598 / 80598 | 48358 / 48358 | +32240 | +32240 |
| input_tokens | 26 / 26 | 18 / 18 | +8 | +8 |
| output_tokens | 6277 / 6277 | 4782 / 4782 | +1495 | +1495 |
| cache_creation_input_tokens | 53194 / 53194 | 49880 / 49880 | +3314 | +3314 |
| cache_read_input_tokens | 573894 / 573894 | 447146 / 447146 | +126748 | +126748 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 0/1 | 1/1 |
