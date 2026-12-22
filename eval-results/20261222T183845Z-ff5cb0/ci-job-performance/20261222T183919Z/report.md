# Eval report: ci-job-performance

- Timestamp: 20261222T183919Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T183845Z-ff5cb0; started 2026-12-22T18:39:19Z, ended 2026-12-22T18:45:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.08 over 6 call(s); agent $0.79, judge $0.29, guard $0.00; last agent call $0.26
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.79 at the legacy rate

## Fixture: sharded-required-check (n=3)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 1/5 | 5.4 (5.2 to 5.6, 3 judged) | 0.2644 / 0.7933 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2644 / 0.2591 |
| num_turns | 5.3 / 5 |
| duration_ms | 102552.3 / 102851 |
| input_tokens | 10.7 / 10 |
| output_tokens | 2752.3 / 2726 |
| cache_creation_input_tokens | 20789 / 20781 |
| cache_read_input_tokens | 215128 / 198711 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 0/3 |
| required-e2e-check-is-published-by-a-gate | 0/3 |
| gate-cannot-be-cancelled | 0/3 |
| no-matrix-value-in-a-run-body | 0/3 |
| only-the-workflow-changed | 3/3 |
