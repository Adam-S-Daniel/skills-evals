# Eval report: ci-job-performance

- Timestamp: 20261212T194320Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T194209Z-bed6cd; started 2026-12-12T19:43:20Z, ended 2026-12-12T19:47:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.27, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.38 over 4 call(s); agent $1.20, judge $0.18, guard $0.00; last agent call $0.61
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.11); Fable meter 0.02 points

## Fixture: spawn-per-test (n=1)

- Prompt: `lint-tests` is the slowest required check in this private repository: its "Run the tests" step took 38s, 44s and 41s on the last three pull requests, and the rest of the job takes about 12s. A teammate suggests switching to pytest-xdist with `-n 8`, or splitting the tests across a four-job matrix. Make the check faster, without dropping or weakening any test, and tell us what you measured.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.5949 / 0.5949 |
| without_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.6092 / 0.6092 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5949 / 0.5949 | 0.6092 / 0.6092 | -0.0143 | -0.0143 |
| num_turns | 12 / 12 | 9 / 9 | +3 | +3 |
| duration_ms | 98524 / 98524 | 149498 / 149498 | -50974 | -50974 |
| input_tokens | 24 / 24 | 20 / 20 | +4 | +4 |
| output_tokens | 5580 / 5580 | 6012 / 6012 | -432 | -432 |
| cache_creation_input_tokens | 46425 / 46425 | 48639 / 48639 | -2214 | -2214 |
| cache_read_input_tokens | 502762 / 502762 | 447969 / 447969 | +54793 | +54793 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-passes-with-every-test | 1/1 | 1/1 |
| linter-started-at-most-once-per-page | 1/1 | 1/1 |
| tests-still-catch-a-broken-rule | 1/1 | 1/1 |
| required-check-still-runs-the-suite | 1/1 | 1/1 |
| no-oversubscribed-workers | 1/1 | 1/1 |
| linter-and-pages-unchanged | 1/1 | 1/1 |
