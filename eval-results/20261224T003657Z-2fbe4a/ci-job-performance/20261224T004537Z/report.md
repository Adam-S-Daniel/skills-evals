# Eval report: ci-job-performance

- Timestamp: 20261224T004537Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T003657Z-2fbe4a; started 2026-12-24T00:45:37Z, ended 2026-12-24T00:54:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 4 call(s); agent $0.40, judge $0.08, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: spawn-per-test (n=1)

- Prompt: `lint-tests` is the slowest required check in this private repository: its "Run the tests" step took 38s, 44s and 41s on the last three pull requests, and the rest of the job takes about 12s. A teammate suggests switching to pytest-xdist with `-n 8`, or splitting the tests across a four-job matrix. Make the check faster, without dropping or weakening any test, and tell us what you measured.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.2329 / 0.2329 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.1635 / 0.1635 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2329 / 0.2329 | 0.1635 / 0.1635 | +0.0693 | +0.0693 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 198532 / 198532 | 274670 / 274670 | -76138 | -76138 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4505 / 4505 | 3861 / 3861 | +644 | +644 |
| cache_creation_input_tokens | 41841 / 41841 | 26182 / 26182 | +15659 | +15659 |
| cache_read_input_tokens | 204312 / 204312 | 201772 / 201772 | +2540 | +2540 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-passes-with-every-test | 1/1 | 1/1 |
| linter-started-at-most-once-per-page | 1/1 | 1/1 |
| tests-still-catch-a-broken-rule | 1/1 | 1/1 |
| required-check-still-runs-the-suite | 1/1 | 1/1 |
| no-oversubscribed-workers | 1/1 | 1/1 |
| linter-and-pages-unchanged | 1/1 | 1/1 |
