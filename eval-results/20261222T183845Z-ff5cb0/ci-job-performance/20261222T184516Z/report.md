# Eval report: ci-job-performance

- Timestamp: 20261222T184516Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T183845Z-ff5cb0; started 2026-12-22T18:45:16Z, ended 2026-12-22T18:46:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.38 over 6 call(s); agent $0.26, judge $0.12, guard $0.00; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.38 at the legacy rate

## Fixture: sharded-required-check (n=3)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 1.7/5 | 7.3 (5.6 to 8.2, 3 judged) | 0.0879 / 0.2637 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.0879 / 0.0877 |
| num_turns | 4 / 4 |
| duration_ms | 14555.3 / 13807 |
| input_tokens | 8 / 8 |
| output_tokens | 1940.3 / 1840 |
| cache_creation_input_tokens | 13369 / 13573 |
| cache_read_input_tokens | 150016.7 / 150198 |
| tool_errors | 2 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 0/3 |
| required-e2e-check-is-published-by-a-gate | 0/3 |
| gate-cannot-be-cancelled | 2/3 |
| no-matrix-value-in-a-run-body | 0/3 |
| only-the-workflow-changed | 3/3 |
