# Eval report: workflow-path-audit

- Timestamp: 20261228T235434Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T235322Z-82bee8; started 2026-12-28T23:54:34Z, ended 2026-12-28T23:55:43Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.75 over 4 call(s); agent $0.53, judge $0.22, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.06); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.53 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.3061 / 0.3061 |
| without_skill | 1 | 0 | 6/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.2196 / 0.2196 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3061 / 0.3061 | 0.2196 / 0.2196 | +0.0865 | +0.0865 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 19491 / 19491 | 20645 / 20645 | -1154 | -1154 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1867 / 1867 | 2039 / 2039 | -172 | -172 |
| cache_creation_input_tokens | 29174 / 29174 | 17654 / 17654 | +11520 | +11520 |
| cache_read_input_tokens | 176544 / 176544 | 187707 / 187707 | -11163 | -11163 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
