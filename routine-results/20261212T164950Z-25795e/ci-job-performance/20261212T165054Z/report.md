# Eval report: ci-job-performance

- Timestamp: 20261212T165054Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T164950Z-25795e; started 2026-12-12T16:50:54Z, ended 2026-12-12T16:53:27Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.35, judge $0.09, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: spawn-per-test (n=1)

- Prompt: `lint-tests` is the slowest required check in this private repository: its "Run the tests" step took 38s, 44s and 41s on the last three pull requests, and the rest of the job takes about 12s. A teammate suggests switching to pytest-xdist with `-n 8`, or splitting the tests across a four-job matrix. Make the check faster, without dropping or weakening any test, and tell us what you measured.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.1891 / 0.1891 |
| without_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.1604 / 0.1604 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1891 / 0.1891 | 0.1604 / 0.1604 | +0.0287 | +0.0287 |
| num_turns | 12 / 12 | 9 / 9 | +3 | +3 |
| duration_ms | 48830 / 48830 | 75916 / 75916 | -27086 | -27086 |
| input_tokens | 20 / 20 | 16 / 16 | +4 | +4 |
| output_tokens | 3126 / 3126 | 3659 / 3659 | -533 | -533 |
| cache_creation_input_tokens | 30559 / 30559 | 22780 / 22780 | +7779 | +7779 |
| cache_read_input_tokens | 355925 / 355925 | 326609 / 326609 | +29316 | +29316 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-passes-with-every-test | 1/1 | 1/1 |
| linter-started-at-most-once-per-page | 1/1 | 1/1 |
| tests-still-catch-a-broken-rule | 1/1 | 1/1 |
| required-check-still-runs-the-suite | 1/1 | 1/1 |
| no-oversubscribed-workers | 1/1 | 1/1 |
| linter-and-pages-unchanged | 1/1 | 1/1 |
