# Eval report: workflow-path-audit

- Timestamp: 20261224T061154Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T060948Z-549e2a; started 2026-12-24T06:11:54Z, ended 2026-12-24T06:13:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.44 to 0.44, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.05 over 4 call(s); agent $0.83, judge $0.22, guard $0.00; last agent call $0.52
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.83 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.3086 / 0.3086 |
| without_skill | 1 | 0 | 6/6 | 8.4 (8.4 to 8.4, 1 judged) | 0.5217 / 0.5217 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3086 / 0.3086 | 0.5217 / 0.5217 | -0.2131 | -0.2131 |
| num_turns | 5 / 5 | 24 / 24 | -19 | -19 |
| duration_ms | 20077 / 20077 | 44223 / 44223 | -24146 | -24146 |
| input_tokens | 10 / 10 | 28 / 28 | -18 | -18 |
| output_tokens | 1896 / 1896 | 5268 / 5268 | -3372 | -3372 |
| cache_creation_input_tokens | 29397 / 29397 | 37674 / 37674 | -8277 | -8277 |
| cache_read_input_tokens | 177158 / 177158 | 574066 / 574066 | -396908 | -396908 |
| tool_errors | 0 / 0 | 8 / 8 | -8 | -8 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
