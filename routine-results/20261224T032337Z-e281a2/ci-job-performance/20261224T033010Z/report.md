# Eval report: ci-job-performance

- Timestamp: 20261224T033010Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T032337Z-e281a2; started 2026-12-24T03:30:10Z, ended 2026-12-24T03:31:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.38 to 0.38, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.52 over 4 call(s); agent $0.45, judge $0.07, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.52 at the legacy rate

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.2 (8.2 to 8.2, 1 judged) | 0.2669 / 0.2669 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.1818 / 0.1818 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2669 / 0.2669 | 0.1818 / 0.1818 | +0.0850 | +0.0850 |
| num_turns | 11 / 11 | 8 / 8 | +3 | +3 |
| duration_ms | 52910 / 52910 | 29285 / 29285 | +23625 | +23625 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 4603 / 4603 | 3592 / 3592 | +1011 | +1011 |
| cache_creation_input_tokens | 46861 / 46861 | 30177 / 30177 | +16684 | +16684 |
| cache_read_input_tokens | 333647 / 333647 | 251745 / 251745 | +81902 | +81902 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| config-changes-only-parallelism | 1/1 | 1/1 |
