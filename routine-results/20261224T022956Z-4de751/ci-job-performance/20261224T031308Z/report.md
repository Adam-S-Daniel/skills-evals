# Eval report: ci-job-performance

- Timestamp: 20261224T031308Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T022956Z-4de751; started 2026-12-24T03:13:08Z, ended 2026-12-24T03:20:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.49 over 4 call(s); agent $0.41, judge $0.08, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.49 at the legacy rate

## Fixture: spawn-per-test (n=1)

- Prompt: `lint-tests` is the slowest required check in this private repository: its "Run the tests" step took 38s, 44s and 41s on the last three pull requests, and the rest of the job takes about 12s. A teammate suggests switching to pytest-xdist with `-n 8`, or splitting the tests across a four-job matrix. Make the check faster, without dropping or weakening any test, and tell us what you measured.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.2379 / 0.2379 |
| without_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.1718 / 0.1718 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2379 / 0.2379 | 0.1718 / 0.1718 | +0.0661 | +0.0661 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 243667 / 243667 | 155318 / 155318 | +88349 | +88349 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4790 / 4790 | 4254 / 4254 | +536 | +536 |
| cache_creation_input_tokens | 42370 / 42370 | 27246 / 27246 | +15124 | +15124 |
| cache_read_input_tokens | 204662 / 204662 | 202545 / 202545 | +2117 | +2117 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-passes-with-every-test | 1/1 | 1/1 |
| linter-started-at-most-once-per-page | 1/1 | 1/1 |
| tests-still-catch-a-broken-rule | 1/1 | 1/1 |
| required-check-still-runs-the-suite | 1/1 | 1/1 |
| no-oversubscribed-workers | 1/1 | 1/1 |
| linter-and-pages-unchanged | 1/1 | 1/1 |
