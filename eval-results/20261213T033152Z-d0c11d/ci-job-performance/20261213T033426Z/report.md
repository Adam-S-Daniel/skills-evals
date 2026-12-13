# Eval report: ci-job-performance

- Timestamp: 20261213T033426Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T033152Z-d0c11d; started 2026-12-13T03:34:26Z, ended 2026-12-13T03:35:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.38 over 4 call(s); agent $0.29, judge $0.09, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.04); Fable meter 0.00 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/5 | 5.8 (5.8 to 5.8, 1 judged) | 0.1422 / 0.1422 |
| without_skill | 1 | 0 | 3/5 | 5.4 (5.4 to 5.4, 1 judged) | 0.1476 / 0.1476 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1422 / 0.1422 | 0.1476 / 0.1476 | -0.0054 | -0.0054 |
| num_turns | 3 / 3 | 4 / 4 | -1 | -1 |
| duration_ms | 11564 / 11564 | 13669 / 13669 | -2105 | -2105 |
| input_tokens | 6 / 6 | 8 / 8 | -2 | -2 |
| output_tokens | 1301 / 1301 | 1490 / 1490 | -189 | -189 |
| cache_creation_input_tokens | 29735 / 29735 | 29545 / 29545 | +190 | +190 |
| cache_read_input_tokens | 102287 / 102287 | 145066 / 145066 | -42779 | -42779 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 1/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 1/1 | 1/1 |
| gate-cannot-be-cancelled | 0/1 | 0/1 |
| no-matrix-value-in-a-run-body | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
