# Eval report: ci-job-performance

- Timestamp: 20261213T001107Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T000951Z-b7ab5f; started 2026-12-13T00:11:07Z, ended 2026-12-13T00:13:19Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.06 over 4 call(s); agent $0.86, judge $0.20, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.08); Fable meter 0.03 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.4601 / 0.4601 |
| without_skill | 1 | 0 | 4/5 | 5.6 (5.6 to 5.6, 1 judged) | 0.3967 / 0.3967 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4601 / 0.4601 | 0.3967 / 0.3967 | +0.0634 | +0.0634 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 57703 / 57703 | 43401 / 43401 | +14302 | +14302 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 4565 / 4565 | 3596 / 3596 | +969 | +969 |
| cache_creation_input_tokens | 39770 / 39770 | 34665 / 34665 | +5105 | +5105 |
| cache_read_input_tokens | 210450 / 210450 | 196547 / 196547 | +13903 | +13903 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 0/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 0/1 | 1/1 |
| gate-cannot-be-cancelled | 1/1 | 0/1 |
| no-matrix-value-in-a-run-body | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
