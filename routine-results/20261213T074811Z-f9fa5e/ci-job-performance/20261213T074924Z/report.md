# Eval report: ci-job-performance

- Timestamp: 20261213T074924Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T074811Z-f9fa5e; started 2026-12-13T07:49:24Z, ended 2026-12-13T07:51:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.02 over 4 call(s); agent $0.81, judge $0.21, guard $0.00; last agent call $0.35
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.08); Fable meter 0.03 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.4637 / 0.4637 |
| without_skill | 1 | 0 | 4/5 | 5.6 (5.6 to 5.6, 1 judged) | 0.3480 / 0.3480 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4637 / 0.4637 | 0.3480 / 0.3480 | +0.1157 | +0.1157 |
| num_turns | 8 / 8 | 4 / 4 | +4 | +4 |
| duration_ms | 49923 / 49923 | 29659 / 29659 | +20264 | +20264 |
| input_tokens | 16 / 16 | 8 / 8 | +8 | +8 |
| output_tokens | 4297 / 4297 | 3096 / 3096 | +1201 | +1201 |
| cache_creation_input_tokens | 39633 / 39633 | 32052 / 32052 | +7581 | +7581 |
| cache_read_input_tokens | 261135 / 261135 | 147977 / 147977 | +113158 | +113158 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 0/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 0/1 | 1/1 |
| gate-cannot-be-cancelled | 1/1 | 0/1 |
| no-matrix-value-in-a-run-body | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
