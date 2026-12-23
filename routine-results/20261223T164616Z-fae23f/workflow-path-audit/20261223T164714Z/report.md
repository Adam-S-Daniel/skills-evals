# Eval report: workflow-path-audit

- Timestamp: 20261223T164714Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T164616Z-fae23f; started 2026-12-23T16:47:14Z, ended 2026-12-23T16:49:28Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 4 call(s); agent $0.51, judge $0.10, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.60 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/8 | 8.4 (8.4 to 8.4, 1 judged) | 0.2147 / 0.2147 |
| without_skill | 1 | 0 | 7/8 | 7.8 (7.8 to 7.8, 1 judged) | 0.2921 / 0.2921 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2147 / 0.2147 | 0.2921 / 0.2921 | -0.0774 | -0.0774 |
| num_turns | 6 / 6 | 9 / 9 | -3 | -3 |
| duration_ms | 40387 / 40387 | 67470 / 67470 | -27083 | -27083 |
| input_tokens | 12 / 12 | 18 / 18 | -6 | -6 |
| output_tokens | 5389 / 5389 | 8500 / 8500 | -3111 | -3111 |
| cache_creation_input_tokens | 34465 / 34465 | 41818 / 41818 | -7353 | -7353 |
| cache_read_input_tokens | 229302 / 229302 | 398008 / 398008 | -168706 | -168706 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 1/1 | 1/1 |
| mixed-change-runs-real-work | 0/1 | 1/1 |
| source-only-runs-real-work | 0/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 0/1 | 0/1 |
