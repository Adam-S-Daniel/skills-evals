# Eval report: workflow-path-audit

- Timestamp: 20261228T224533Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T224418Z-6c26fc; started 2026-12-28T22:45:33Z, ended 2026-12-28T22:46:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.35 over 4 call(s); agent $0.26, judge $0.09, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.35 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.4 (9.4 to 9.4, 1 judged) | 0.1573 / 0.1573 |
| without_skill | 1 | 0 | 6/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.1019 / 0.1019 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1573 / 0.1573 | 0.1019 / 0.1019 | +0.0554 | +0.0554 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 18266 / 18266 | 18569 / 18569 | -303 | -303 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 1898 / 1898 | 1811 / 1811 | +87 | +87 |
| cache_creation_input_tokens | 29106 / 29106 | 17303 / 17303 | +11803 | +11803 |
| cache_read_input_tokens | 218916 / 218916 | 146060 / 146060 | +72856 | +72856 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
