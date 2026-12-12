# Eval report: ci-job-performance

- Timestamp: 20261212T105641Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T105530Z-965e4b; started 2026-12-12T10:56:41Z, ended 2026-12-12T10:57:34Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.27 over 4 call(s); agent $0.19, judge $0.08, guard $0.00; last agent call $0.07
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.03); Fable meter 0.00 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/5 | 5.8 (5.8 to 5.8, 1 judged) | 0.1168 / 0.1168 |
| without_skill | 1 | 0 | 4/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.0709 / 0.0709 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1168 / 0.1168 | 0.0709 / 0.0709 | +0.0459 | +0.0459 |
| num_turns | 3 / 3 | 3 / 3 | 0 | 0 |
| duration_ms | 13369 / 13369 | 11111 / 11111 | +2258 | +2258 |
| input_tokens | 6 / 6 | 6 / 6 | 0 | 0 |
| output_tokens | 1399 / 1399 | 1250 / 1250 | +149 | +149 |
| cache_creation_input_tokens | 23457 / 23457 | 12100 / 12100 | +11357 | +11357 |
| cache_read_input_tokens | 89497 / 89497 | 99763 / 99763 | -10266 | -10266 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 1/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 1/1 | 1/1 |
| gate-cannot-be-cancelled | 0/1 | 1/1 |
| no-matrix-value-in-a-run-body | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
