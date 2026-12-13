# Eval report: ci-job-performance

- Timestamp: 20261213T101449Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T101334Z-2e34f0; started 2026-12-13T10:14:49Z, ended 2026-12-13T10:16:41Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.35, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.00 over 4 call(s); agent $0.81, judge $0.20, guard $0.00; last agent call $0.42
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.07); Fable meter 0.03 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.3912 / 0.3912 |
| without_skill | 1 | 0 | 4/5 | 5.4 (5.4 to 5.4, 1 judged) | 0.4165 / 0.4165 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3912 / 0.3912 | 0.4165 / 0.4165 | -0.0252 | -0.0252 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 31295 / 31295 | 49158 / 49158 | -17863 | -17863 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 3108 / 3108 | 4062 / 4062 | -954 | -954 |
| cache_creation_input_tokens | 35986 / 35986 | 33727 / 33727 | +2259 | +2259 |
| cache_read_input_tokens | 205743 / 205743 | 287452 / 287452 | -81709 | -81709 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 0/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 0/1 | 1/1 |
| gate-cannot-be-cancelled | 1/1 | 0/1 |
| no-matrix-value-in-a-run-body | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
