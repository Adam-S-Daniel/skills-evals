# Eval report: workflow-path-audit

- Timestamp: 20261224T035621Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T035405Z-fd49a8; started 2026-12-24T03:56:21Z, ended 2026-12-24T03:57:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.39 to 0.39, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.52 over 4 call(s); agent $0.44, judge $0.08, guard $0.00; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.52 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.4 (9.4 to 9.4, 1 judged) | 0.3527 / 0.3527 |
| without_skill | 1 | 0 | 6/6 | 9.4 (9.4 to 9.4, 1 judged) | 0.0903 / 0.0903 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3527 / 0.3527 | 0.0903 / 0.0903 | +0.2624 | +0.2624 |
| num_turns | 36 / 36 | 4 / 4 | +32 | +32 |
| duration_ms | 58892 / 58892 | 14825 / 14825 | +44067 | +44067 |
| input_tokens | 32 / 32 | 8 / 8 | +24 | +24 |
| output_tokens | 7301 / 7301 | 1638 / 1638 | +5663 | +5663 |
| cache_creation_input_tokens | 52559 / 52559 | 14864 / 14864 | +37695 | +37695 |
| cache_read_input_tokens | 693868 / 693868 | 144751 / 144751 | +549117 | +549117 |
| tool_errors | 7 / 7 | 1 / 1 | +6 | +6 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
