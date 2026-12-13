# Eval report: ci-job-performance

- Timestamp: 20261213T041753Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T041644Z-bd0254; started 2026-12-13T04:17:53Z, ended 2026-12-13T04:19:36Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.87 over 2 call(s); agent $0.87, judge $0.00, guard $0.00; last agent call $0.38
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.07); Fable meter 0.00 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | skipped: the version with the skill passed more checks (4 of 5 vs 3 of 5) | 0.4918 / 0.4918 |
| without_skill | 1 | 0 | 3/5 | skipped: the version with the skill passed more checks (4 of 5 vs 3 of 5) | 0.3792 / 0.3792 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4918 / 0.4918 | 0.3792 / 0.3792 | +0.1126 | +0.1126 |
| num_turns | 10 / 10 | 5 / 5 | +5 | +5 |
| duration_ms | 56665 / 56665 | 38902 / 38902 | +17763 | +17763 |
| input_tokens | 20 / 20 | 12 / 12 | +8 | +8 |
| output_tokens | 4628 / 4628 | 3232 / 3232 | +1396 | +1396 |
| cache_creation_input_tokens | 39594 / 39594 | 33471 / 33471 | +6123 | +6123 |
| cache_read_input_tokens | 370580 / 370580 | 195017 / 195017 | +175563 | +175563 |
| tool_errors | 4 / 4 | 1 / 1 | +3 | +3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 1/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 0/1 | 1/1 |
| gate-cannot-be-cancelled | 1/1 | 0/1 |
| no-matrix-value-in-a-run-body | 1/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
