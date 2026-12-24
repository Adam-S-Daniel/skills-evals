# Eval report: ci-job-performance

- Timestamp: 20261224T033158Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T032337Z-e281a2; started 2026-12-24T03:31:58Z, ended 2026-12-24T03:39:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.38 to 0.38, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.46 over 4 call(s); agent $1.28, judge $0.18, guard $0.00; last agent call $0.54
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.12 points of the weekly meter (0.12 to 0.12); Fable meter 0.02 points; 2 role total(s) without token counts priced from $1.27 at the legacy rate

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.7375 / 0.7375 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.5442 / 0.5442 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.7375 / 0.7375 | 0.5442 / 0.5442 | +0.1933 | +0.1933 |
| num_turns | 15 / 15 | 12 / 12 | +3 | +3 |
| duration_ms | 258732 / 258732 | 134704 / 134704 | +124028 | +124028 |
| input_tokens | 22 / 22 | 16 / 16 | +6 | +6 |
| output_tokens | 6276 / 6276 | 6689 / 6689 | -413 | -413 |
| cache_creation_input_tokens | 63019 / 63019 | 41813 / 41813 | +21206 | +21206 |
| cache_read_input_tokens | 508154 / 508154 | 347614 / 347614 | +160540 | +160540 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| config-changes-only-parallelism | 1/1 | 1/1 |
