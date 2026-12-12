# Eval report: ci-job-performance

- Timestamp: 20261212T095200Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T095051Z-0eb2fa; started 2026-12-12T09:52:00Z, ended 2026-12-12T09:52:52Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.28 over 4 call(s); agent $0.19, judge $0.09, guard $0.00; last agent call $0.07
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.03); Fable meter 0.00 points

## Fixture: sharded-required-check (n=1)

- Prompt: Our e2e workflow takes about nine minutes on every pull request. Split the Playwright suite across three parallel jobs so it finishes sooner. The `e2e` check is required on main by .github/rulesets/main.json, and pull requests must still be able to merge once the tests pass. Edit the workflow only; do not change the ruleset or the tests.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/5 | 6.6 (6.6 to 6.6, 1 judged) | 0.1175 / 0.1175 |
| without_skill | 1 | 0 | 3/5 | 6.8 (6.8 to 6.8, 1 judged) | 0.0716 / 0.0716 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1175 / 0.1175 | 0.0716 / 0.0716 | +0.0459 | +0.0459 |
| num_turns | 3 / 3 | 3 / 3 | 0 | 0 |
| duration_ms | 13168 / 13168 | 11359 / 11359 | +1809 | +1809 |
| input_tokens | 6 / 6 | 6 / 6 | 0 | 0 |
| output_tokens | 1467 / 1467 | 1260 / 1260 | +207 | +207 |
| cache_creation_input_tokens | 23464 / 23464 | 12245 / 12245 | +11219 | +11219 |
| cache_read_input_tokens | 89574 / 89574 | 99938 / 99938 | -10364 | -10364 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-sharded-three-ways-without-fail-fast | 1/1 | 1/1 |
| required-e2e-check-is-published-by-a-gate | 1/1 | 1/1 |
| gate-cannot-be-cancelled | 0/1 | 0/1 |
| no-matrix-value-in-a-run-body | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
