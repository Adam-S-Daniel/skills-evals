# Eval report: ci-job-performance

- Timestamp: 20261213T060751Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T060637Z-49a1b2; started 2026-12-13T06:07:51Z, ended 2026-12-13T06:09:18Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.82 over 2 call(s); agent $0.82, judge $0.00, guard $0.00; last agent call $0.39
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.06); Fable meter 0.00 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | skipped: the version with the skill passed more checks (5 of 5 vs 4 of 5) | 0.4239 / 0.4239 |
| without_skill | 1 | 0 | 4/5 | skipped: the version with the skill passed more checks (5 of 5 vs 4 of 5) | 0.3941 / 0.3941 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4239 / 0.4239 | 0.3941 / 0.3941 | +0.0298 | +0.0298 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 34576 / 34576 | 44436 / 44436 | -9860 | -9860 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 3654 / 3654 | 3622 / 3622 | +32 | +32 |
| cache_creation_input_tokens | 37403 / 37403 | 34256 / 34256 | +3147 | +3147 |
| cache_read_input_tokens | 257674 / 257674 | 195711 / 195711 | +61963 | +61963 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 1/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 1/1 | 1/1 |
| gate-cannot-be-cancelled | 1/1 | 0/1 |
| no-matrix-value-in-a-run-body | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
