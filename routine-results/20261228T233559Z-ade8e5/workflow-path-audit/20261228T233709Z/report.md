# Eval report: workflow-path-audit

- Timestamp: 20261228T233709Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T233559Z-ade8e5; started 2026-12-28T23:37:09Z, ended 2026-12-28T23:39:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.03 over 4 call(s); agent $0.81, judge $0.21, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.81 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.5938 / 0.5938 |
| without_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.2191 / 0.2191 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5938 / 0.5938 | 0.2191 / 0.2191 | +0.3748 | +0.3748 |
| num_turns | 19 / 19 | 5 / 5 | +14 | +14 |
| duration_ms | 63764 / 63764 | 22791 / 22791 | +40973 | +40973 |
| input_tokens | 28 / 28 | 10 / 10 | +18 | +18 |
| output_tokens | 4545 / 4545 | 2055 / 2055 | +2490 | +2490 |
| cache_creation_input_tokens | 48858 / 48858 | 17540 / 17540 | +31318 | +31318 |
| cache_read_input_tokens | 559792 / 559792 | 188055 / 188055 | +371737 | +371737 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
