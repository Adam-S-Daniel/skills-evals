# Eval report: ci-job-performance

- Timestamp: 20261224T004953Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T004431Z-0f6ea4; started 2026-12-24T00:49:53Z, ended 2026-12-24T00:52:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 4 call(s); agent $0.52, judge $0.08, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.60 at the legacy rate

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.3074 / 0.3074 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.2175 / 0.2175 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3074 / 0.3074 | 0.2175 / 0.2175 | +0.0898 | +0.0898 |
| num_turns | 12 / 12 | 11 / 11 | +1 | +1 |
| duration_ms | 56849 / 56849 | 61201 / 61201 | -4352 | -4352 |
| input_tokens | 20 / 20 | 18 / 18 | +2 | +2 |
| output_tokens | 5251 / 5251 | 5500 / 5500 | -249 | -249 |
| cache_creation_input_tokens | 51871 / 51871 | 30431 / 30431 | +21440 | +21440 |
| cache_read_input_tokens | 473235 / 473235 | 407517 / 407517 | +65718 | +65718 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| config-changes-only-parallelism | 1/1 | 1/1 |
