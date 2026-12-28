# Eval report: workflow-path-audit

- Timestamp: 20261228T235544Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T235322Z-82bee8; started 2026-12-28T23:55:44Z, ended 2026-12-28T23:56:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.36 over 4 call(s); agent $0.28, judge $0.09, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.36 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.1628 / 0.1628 |
| without_skill | 1 | 0 | 6/6 | 9.6 (9.6 to 9.6, 1 judged) | 0.1145 / 0.1145 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1628 / 0.1628 | 0.1145 / 0.1145 | +0.0483 | +0.0483 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 24022 / 24022 | 21266 / 21266 | +2756 | +2756 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 2368 / 2368 | 2261 / 2261 | +107 | +107 |
| cache_creation_input_tokens | 29326 / 29326 | 17248 / 17248 | +12078 | +12078 |
| cache_read_input_tokens | 218352 / 218352 | 229021 / 229021 | -10669 | -10669 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
