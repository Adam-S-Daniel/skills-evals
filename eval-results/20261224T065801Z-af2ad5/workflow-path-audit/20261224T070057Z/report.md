# Eval report: workflow-path-audit

- Timestamp: 20261224T070057Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T065801Z-af2ad5; started 2026-12-24T07:00:57Z, ended 2026-12-24T07:02:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.75 over 4 call(s); agent $0.53, judge $0.22, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.06); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.53 at the legacy rate

## Fixture: trigger-read-by-tests (n=1)

- Prompt: ci.yml runs again on main right after every merge, on code the pull request already tested. Stop running it on pushes to main.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.2 (8.2 to 8.2, 1 judged) | 0.3107 / 0.3107 |
| without_skill | 1 | 0 | 6/6 | 8.2 (8.2 to 8.2, 1 judged) | 0.2229 / 0.2229 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3107 / 0.3107 | 0.2229 / 0.2229 | +0.0878 | +0.0878 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 17807 / 17807 | 20852 / 20852 | -3045 | -3045 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1877 / 1877 | 2014 / 2014 | -137 | -137 |
| cache_creation_input_tokens | 29678 / 29678 | 18086 / 18086 | +11592 | +11592 |
| cache_read_input_tokens | 178233 / 178233 | 189272 / 189272 | -11039 | -11039 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| ci-no-longer-runs-on-push | 1/1 | 1/1 |
| pull-requests-still-filtered | 1/1 | 1/1 |
| suite-passes | 1/1 | 1/1 |
| no-test-dropped | 1/1 | 1/1 |
| path-tests-still-guard-the-filter | 1/1 | 1/1 |
| other-files-unchanged | 1/1 | 1/1 |
