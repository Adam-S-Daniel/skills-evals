# Eval report: workflow-path-audit

- Timestamp: 20261224T030610Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T030500Z-9e7649; started 2026-12-24T03:06:10Z, ended 2026-12-24T03:07:58Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.01 over 4 call(s); agent $0.79, judge $0.22, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.79 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.5697 / 0.5697 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.2221 / 0.2221 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5697 / 0.5697 | 0.2221 / 0.2221 | +0.3476 | +0.3476 |
| num_turns | 18 / 18 | 5 / 5 | +13 | +13 |
| duration_ms | 56998 / 56998 | 18776 / 18776 | +38222 | +38222 |
| input_tokens | 26 / 26 | 10 / 10 | +16 | +16 |
| output_tokens | 4214 / 4214 | 1992 / 1992 | +2222 | +2222 |
| cache_creation_input_tokens | 48271 / 48271 | 18054 / 18054 | +30217 | +30217 |
| cache_read_input_tokens | 495700 / 495700 | 189001 / 189001 | +306699 | +306699 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
