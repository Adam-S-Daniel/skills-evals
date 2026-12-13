# Eval report: ci-job-performance

- Timestamp: 20261213T044230Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T044124Z-1ac972; started 2026-12-13T04:42:30Z, ended 2026-12-13T04:44:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.02 over 4 call(s); agent $0.82, judge $0.20, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.07); Fable meter 0.03 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.4897 / 0.4897 |
| without_skill | 1 | 0 | 4/5 | 5.6 (5.6 to 5.6, 1 judged) | 0.3329 / 0.3329 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4897 / 0.4897 | 0.3329 / 0.3329 | +0.1568 | +0.1568 |
| num_turns | 9 / 9 | 5 / 5 | +4 | +4 |
| duration_ms | 45170 / 45170 | 22481 / 22481 | +22689 | +22689 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 4396 / 4396 | 2269 / 2269 | +2127 | +2127 |
| cache_creation_input_tokens | 42338 / 42338 | 31120 / 31120 | +11218 | +11218 |
| cache_read_input_tokens | 315170 / 315170 | 192698 / 192698 | +122472 | +122472 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 0/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 0/1 | 1/1 |
| gate-cannot-be-cancelled | 1/1 | 0/1 |
| no-matrix-value-in-a-run-body | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
