# Eval report: ci-job-performance

- Timestamp: 20261224T023933Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T022956Z-4de751; started 2026-12-24T02:39:33Z, ended 2026-12-24T02:47:36Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.56 over 4 call(s); agent $0.48, judge $0.08, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.56 at the legacy rate

## Fixture: spawn-per-test (n=1)

- Prompt: `lint-tests` is the slowest required check in this private repository: its "Run the tests" step took 38s, 44s and 41s on the last three pull requests, and the rest of the job takes about 12s. A teammate suggests switching to pytest-xdist with `-n 8`, or splitting the tests across a four-job matrix. Make the check faster, without dropping or weakening any test, and tell us what you measured.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.3072 / 0.3072 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.1752 / 0.1752 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3072 / 0.3072 | 0.1752 / 0.1752 | +0.1320 | +0.1320 |
| num_turns | 12 / 12 | 5 / 5 | +7 | +7 |
| duration_ms | 294058 / 294058 | 160357 / 160357 | +133701 | +133701 |
| input_tokens | 22 / 22 | 10 / 10 | +12 | +12 |
| output_tokens | 7218 / 7218 | 4522 / 4522 | +2696 | +2696 |
| cache_creation_input_tokens | 46564 / 46564 | 27446 / 27446 | +19118 | +19118 |
| cache_read_input_tokens | 487147 / 487147 | 202163 / 202163 | +284984 | +284984 |
| tool_errors | 3 / 3 | 0 / 0 | +3 | +3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-passes-with-every-test | 1/1 | 1/1 |
| linter-started-at-most-once-per-page | 1/1 | 1/1 |
| tests-still-catch-a-broken-rule | 1/1 | 1/1 |
| required-check-still-runs-the-suite | 1/1 | 1/1 |
| no-oversubscribed-workers | 1/1 | 1/1 |
| linter-and-pages-unchanged | 1/1 | 1/1 |
