# Eval report: ci-job-performance

- Timestamp: 20261213T065310Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T065155Z-642995; started 2026-12-13T06:53:10Z, ended 2026-12-13T06:55:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.90 over 2 call(s); agent $0.90, judge $0.00, guard $0.00; last agent call $0.39
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.07); Fable meter 0.00 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | skipped: the version with the skill passed more checks (5 of 5 vs 3 of 5) | 0.5101 / 0.5101 |
| without_skill | 1 | 0 | 3/5 | skipped: the version with the skill passed more checks (5 of 5 vs 3 of 5) | 0.3916 / 0.3916 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5101 / 0.5101 | 0.3916 / 0.3916 | +0.1185 | +0.1185 |
| num_turns | 10 / 10 | 5 / 5 | +5 | +5 |
| duration_ms | 68550 / 68550 | 44996 / 44996 | +23554 | +23554 |
| input_tokens | 20 / 20 | 12 / 12 | +8 | +8 |
| output_tokens | 5344 / 5344 | 3737 / 3737 | +1607 | +1607 |
| cache_creation_input_tokens | 40049 / 40049 | 33721 / 33721 | +6328 | +6328 |
| cache_read_input_tokens | 369888 / 369888 | 195216 / 195216 | +174672 | +174672 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 1/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 1/1 | 1/1 |
| gate-cannot-be-cancelled | 1/1 | 0/1 |
| no-matrix-value-in-a-run-body | 1/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
