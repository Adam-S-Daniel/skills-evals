# Eval report: ci-job-performance

- Timestamp: 20261213T005130Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T005019Z-7fbe07; started 2026-12-13T00:51:30Z, ended 2026-12-13T00:53:20Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.98 over 4 call(s); agent $0.78, judge $0.20, guard $0.00; last agent call $0.35
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.07); Fable meter 0.03 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.4339 / 0.4339 |
| without_skill | 1 | 0 | 4/5 | 5.6 (5.6 to 5.6, 1 judged) | 0.3475 / 0.3475 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4339 / 0.4339 | 0.3475 / 0.3475 | +0.0864 | +0.0864 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 49358 / 49358 | 29385 / 29385 | +19973 | +19973 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 4012 / 4012 | 2936 / 2936 | +1076 | +1076 |
| cache_creation_input_tokens | 37947 / 37947 | 31297 / 31297 | +6650 | +6650 |
| cache_read_input_tokens | 206819 / 206819 | 191906 / 191906 | +14913 | +14913 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 0/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 0/1 | 1/1 |
| gate-cannot-be-cancelled | 1/1 | 0/1 |
| no-matrix-value-in-a-run-body | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
