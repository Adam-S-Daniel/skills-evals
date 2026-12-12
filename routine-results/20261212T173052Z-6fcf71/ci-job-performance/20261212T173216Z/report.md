# Eval report: ci-job-performance

- Timestamp: 20261212T173216Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T173052Z-6fcf71; started 2026-12-12T17:32:16Z, ended 2026-12-12T17:34:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.24 to 0.24, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.32, judge $0.09, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: spawn-per-test (n=1)

- Prompt: `lint-tests` is the slowest required check in this private repository: its "Run the tests" step took 38s, 44s and 41s on the last three pull requests, and the rest of the job takes about 12s. A teammate suggests switching to pytest-xdist with `-n 8`, or splitting the tests across a four-job matrix. Make the check faster, without dropping or weakening any test, and tell us what you measured.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.1971 / 0.1971 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.1253 / 0.1253 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1971 / 0.1971 | 0.1253 / 0.1253 | +0.0718 | +0.0718 |
| num_turns | 12 / 12 | 9 / 9 | +3 | +3 |
| duration_ms | 63343 / 63343 | 62606 / 62606 | +737 | +737 |
| input_tokens | 20 / 20 | 16 / 16 | +4 | +4 |
| output_tokens | 3516 / 3516 | 3074 / 3074 | +442 | +442 |
| cache_creation_input_tokens | 31528 / 31528 | 16114 / 16114 | +15414 | +15414 |
| cache_read_input_tokens | 358085 / 358085 | 301023 / 301023 | +57062 | +57062 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-passes-with-every-test | 1/1 | 1/1 |
| linter-started-at-most-once-per-page | 1/1 | 1/1 |
| tests-still-catch-a-broken-rule | 1/1 | 1/1 |
| required-check-still-runs-the-suite | 1/1 | 1/1 |
| no-oversubscribed-workers | 1/1 | 1/1 |
| linter-and-pages-unchanged | 1/1 | 1/1 |
