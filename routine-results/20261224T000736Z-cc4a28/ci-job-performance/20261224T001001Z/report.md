# Eval report: ci-job-performance

- Timestamp: 20261224T001001Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T000736Z-cc4a28; started 2026-12-24T00:10:01Z, ended 2026-12-24T00:11:09Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.29 over 2 call(s); agent $0.29, judge $0.00, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.28 at the legacy rate

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | skipped: the version with the skill passed more checks (5 of 5 vs 3 of 5) | 0.1614 / 0.1614 |
| without_skill | 1 | 0 | 3/5 | skipped: the version with the skill passed more checks (5 of 5 vs 3 of 5) | 0.1254 / 0.1254 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1614 / 0.1614 | 0.1254 / 0.1254 | +0.0360 | +0.0360 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 22282 / 22282 | 36003 / 36003 | -13721 | -13721 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 2759 / 2759 | 3144 / 3144 | -385 | -385 |
| cache_creation_input_tokens | 29967 / 29967 | 17083 / 17083 | +12884 | +12884 |
| cache_read_input_tokens | 138868 / 138868 | 183653 / 183653 | -44785 | -44785 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 1/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 1/1 | 1/1 |
| gate-cannot-be-cancelled | 1/1 | 0/1 |
| no-matrix-value-in-a-run-body | 1/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
