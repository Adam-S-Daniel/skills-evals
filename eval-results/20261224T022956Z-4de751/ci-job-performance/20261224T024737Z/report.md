# Eval report: ci-job-performance

- Timestamp: 20261224T024737Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T022956Z-4de751; started 2026-12-24T02:47:37Z, ended 2026-12-24T02:53:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.09 over 4 call(s); agent $0.92, judge $0.17, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.08 to 0.10); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.90 at the legacy rate

## Fixture: spawn-per-test (n=1)

- Prompt: `lint-tests` is the slowest required check in this private repository: its "Run the tests" step took 38s, 44s and 41s on the last three pull requests, and the rest of the job takes about 12s. A teammate suggests switching to pytest-xdist with `-n 8`, or splitting the tests across a four-job matrix. Make the check faster, without dropping or weakening any test, and tell us what you measured.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.5149 / 0.5149 |
| without_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.4015 / 0.4015 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5149 / 0.5149 | 0.4015 / 0.4015 | +0.1135 | +0.1135 |
| num_turns | 10 / 10 | 7 / 7 | +3 | +3 |
| duration_ms | 183499 / 183499 | 154126 / 154126 | +29373 | +29373 |
| input_tokens | 18 / 18 | 12 / 12 | +6 | +6 |
| output_tokens | 6005 / 6005 | 5034 / 5034 | +971 | +971 |
| cache_creation_input_tokens | 40808 / 40808 | 31368 / 31368 | +9440 | +9440 |
| cache_read_input_tokens | 297188 / 297188 | 206995 / 206995 | +90193 | +90193 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-passes-with-every-test | 1/1 | 1/1 |
| linter-started-at-most-once-per-page | 1/1 | 1/1 |
| tests-still-catch-a-broken-rule | 1/1 | 1/1 |
| required-check-still-runs-the-suite | 1/1 | 1/1 |
| no-oversubscribed-workers | 1/1 | 1/1 |
| linter-and-pages-unchanged | 1/1 | 1/1 |
