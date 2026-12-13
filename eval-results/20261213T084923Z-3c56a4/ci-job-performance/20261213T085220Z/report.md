# Eval report: ci-job-performance

- Timestamp: 20261213T085220Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T084923Z-3c56a4; started 2026-12-13T08:52:20Z, ended 2026-12-13T08:53:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 4 call(s); agent $0.30, judge $0.09, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.04); Fable meter 0.00 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/5 | 5.4 (5.4 to 5.4, 1 judged) | 0.1479 / 0.1479 |
| without_skill | 1 | 0 | 3/5 | 5.4 (5.4 to 5.4, 1 judged) | 0.1481 / 0.1481 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1479 / 0.1479 | 0.1481 / 0.1481 | -0.0002 | -0.0002 |
| num_turns | 4 / 4 | 4 / 4 | 0 | 0 |
| duration_ms | 12966 / 12966 | 13964 / 13964 | -998 | -998 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 1394 / 1394 | 1527 / 1527 | -133 | -133 |
| cache_creation_input_tokens | 29834 / 29834 | 29583 / 29583 | +251 | +251 |
| cache_read_input_tokens | 145933 / 145933 | 144971 / 144971 | +962 | +962 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 1/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 1/1 | 1/1 |
| gate-cannot-be-cancelled | 0/1 | 0/1 |
| no-matrix-value-in-a-run-body | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
