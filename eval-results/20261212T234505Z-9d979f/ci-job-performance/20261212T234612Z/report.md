# Eval report: ci-job-performance

- Timestamp: 20261212T234612Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T234505Z-9d979f; started 2026-12-12T23:46:12Z, ended 2026-12-12T23:47:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.78 over 2 call(s); agent $0.78, judge $0.00, guard $0.00; last agent call $0.35
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | skipped: the version with the skill passed more checks (5 of 5 vs 2 of 5) | 0.4239 / 0.4239 |
| without_skill | 1 | 0 | 2/5 | skipped: the version with the skill passed more checks (5 of 5 vs 2 of 5) | 0.3523 / 0.3523 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4239 / 0.4239 | 0.3523 / 0.3523 | +0.0716 | +0.0716 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 40076 / 40076 | 28585 / 28585 | +11491 | +11491 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 3756 / 3756 | 2881 / 2881 | +875 | +875 |
| cache_creation_input_tokens | 37115 / 37115 | 31966 / 31966 | +5149 | +5149 |
| cache_read_input_tokens | 258824 / 258824 | 194409 / 194409 | +64415 | +64415 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 1/1 | 0/1 |
| required-e2e-check-is-published-by-a-gate | 1/1 | 0/1 |
| gate-cannot-be-cancelled | 1/1 | 0/1 |
| no-matrix-value-in-a-run-body | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
