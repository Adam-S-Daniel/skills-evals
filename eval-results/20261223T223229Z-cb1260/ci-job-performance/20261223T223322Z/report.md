# Eval report: ci-job-performance

- Timestamp: 20261223T223322Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T223229Z-cb1260; started 2026-12-23T22:33:22Z, ended 2026-12-23T22:42:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.31 to 0.31, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.53 over 4 call(s); agent $0.45, judge $0.08, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.52 at the legacy rate

## Fixture: spawn-per-test (n=1)

- Prompt: `lint-tests` is the slowest required check in this private repository: its "Run the tests" step took 38s, 44s and 41s on the last three pull requests, and the rest of the job takes about 12s. A teammate suggests switching to pytest-xdist with `-n 8`, or splitting the tests across a four-job matrix. Make the check faster, without dropping or weakening any test, and tell us what you measured.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.2346 / 0.2346 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.2172 / 0.2172 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2346 / 0.2346 | 0.2172 / 0.2172 | +0.0174 | +0.0174 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 188121 / 188121 | 342887 / 342887 | -154766 | -154766 |
| input_tokens | 14 / 14 | 16 / 16 | -2 | -2 |
| output_tokens | 4076 / 4076 | 5721 / 5721 | -1645 | -1645 |
| cache_creation_input_tokens | 41971 / 41971 | 30003 / 30003 | +11968 | +11968 |
| cache_read_input_tokens | 258952 / 258952 | 309792 / 309792 | -50840 | -50840 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-passes-with-every-test | 1/1 | 1/1 |
| linter-started-at-most-once-per-page | 1/1 | 1/1 |
| tests-still-catch-a-broken-rule | 1/1 | 1/1 |
| required-check-still-runs-the-suite | 1/1 | 1/1 |
| no-oversubscribed-workers | 1/1 | 1/1 |
| linter-and-pages-unchanged | 1/1 | 1/1 |
