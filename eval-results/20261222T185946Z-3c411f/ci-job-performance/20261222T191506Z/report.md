# Eval report: ci-job-performance

- Timestamp: 20261222T191506Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T185946Z-3c411f; started 2026-12-22T19:15:06Z, ended 2026-12-22T19:27:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.61 over 6 call(s); agent $0.49, judge $0.12, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.61 at the legacy rate

## Fixture: spawn-per-test (n=3)

- Prompt: `lint-tests` is the slowest required check in this private repository: its "Run the tests" step took 38s, 44s and 41s on the last three pull requests, and the rest of the job takes about 12s. A teammate suggests switching to pytest-xdist with `-n 8`, or splitting the tests across a four-job matrix. Make the check faster, without dropping or weakening any test, and tell us what you measured.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6/6 | 8.6 (8.6 to 8.6, 3 judged) | 0.1627 / 0.4882 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1627 / 0.1625 |
| num_turns | 5 / 5 |
| duration_ms | 231907.3 / 234989 |
| input_tokens | 10 / 10 |
| output_tokens | 4031.3 / 4030 |
| cache_creation_input_tokens | 25288 / 25234 |
| cache_read_input_tokens | 212501.3 / 212247 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| suite-passes-with-every-test | 3/3 |
| linter-started-at-most-once-per-page | 3/3 |
| tests-still-catch-a-broken-rule | 3/3 |
| required-check-still-runs-the-suite | 3/3 |
| no-oversubscribed-workers | 3/3 |
| linter-and-pages-unchanged | 3/3 |
