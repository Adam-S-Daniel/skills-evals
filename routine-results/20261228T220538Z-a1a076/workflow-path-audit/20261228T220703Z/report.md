# Eval report: workflow-path-audit

- Timestamp: 20261228T220703Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T220538Z-a1a076; started 2026-12-28T22:07:03Z, ended 2026-12-28T22:08:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.03 to 0.03, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.32 over 4 call(s); agent $0.25, judge $0.08, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.32 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.6 (9.6 to 9.6, 1 judged) | 0.1430 / 0.1430 |
| without_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.1022 / 0.1022 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1430 / 0.1430 | 0.1022 / 0.1022 | +0.0408 | +0.0408 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 24809 / 24809 | 20575 / 20575 | +4234 | +4234 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1266 / 1266 | 1863 / 1863 | -597 | -597 |
| cache_creation_input_tokens | 28216 / 28216 | 16268 / 16268 | +11948 | +11948 |
| cache_read_input_tokens | 174755 / 174755 | 184977 / 184977 | -10222 | -10222 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
