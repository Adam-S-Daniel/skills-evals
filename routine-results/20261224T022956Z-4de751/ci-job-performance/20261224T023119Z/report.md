# Eval report: ci-job-performance

- Timestamp: 20261224T023119Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T022956Z-4de751; started 2026-12-24T02:31:19Z, ended 2026-12-24T02:39:31Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.35 to 0.36, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.14 over 4 call(s); agent $0.98, judge $0.16, guard $0.00; last agent call $0.44
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.97 at the legacy rate

## Fixture: spawn-per-test (n=1)

- Prompt: `lint-tests` is the slowest required check in this private repository: its "Run the tests" step took 38s, 44s and 41s on the last three pull requests, and the rest of the job takes about 12s. A teammate suggests switching to pytest-xdist with `-n 8`, or splitting the tests across a four-job matrix. Make the check faster, without dropping or weakening any test, and tell us what you measured.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.5461 / 0.5461 |
| without_skill | 1 | 0 | 6/6 | 9.0 (9.0 to 9.0, 1 judged) | 0.4388 / 0.4388 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5461 / 0.5461 | 0.4388 / 0.4388 | +0.1073 | +0.1073 |
| num_turns | 9 / 9 | 11 / 11 | -2 | -2 |
| duration_ms | 209945 / 209945 | 253995 / 253995 | -44050 | -44050 |
| input_tokens | 16 / 16 | 16 / 16 | 0 | 0 |
| output_tokens | 5824 / 5824 | 5026 / 5026 | +798 | +798 |
| cache_creation_input_tokens | 45937 / 45937 | 33499 / 33499 | +12438 | +12438 |
| cache_read_input_tokens | 262307 / 262307 | 305449 / 305449 | -43142 | -43142 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-passes-with-every-test | 1/1 | 1/1 |
| linter-started-at-most-once-per-page | 1/1 | 1/1 |
| tests-still-catch-a-broken-rule | 1/1 | 1/1 |
| required-check-still-runs-the-suite | 1/1 | 1/1 |
| no-oversubscribed-workers | 1/1 | 1/1 |
| linter-and-pages-unchanged | 1/1 | 1/1 |
