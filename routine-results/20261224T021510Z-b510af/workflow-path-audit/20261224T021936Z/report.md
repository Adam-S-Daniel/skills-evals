# Eval report: workflow-path-audit

- Timestamp: 20261224T021936Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T021510Z-b510af; started 2026-12-24T02:19:36Z, ended 2026-12-24T02:22:50Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.35, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.75 over 4 call(s); agent $0.65, judge $0.10, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.75 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 8.0 (8.0 to 8.0, 1 judged) | 0.3169 / 0.3169 |
| without_skill | 1 | 0 | 7/8 | 7.8 (7.8 to 7.8, 1 judged) | 0.3327 / 0.3327 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3169 / 0.3169 | 0.3327 / 0.3327 | -0.0158 | -0.0158 |
| num_turns | 14 / 14 | 18 / 18 | -4 | -4 |
| duration_ms | 82294 / 82294 | 88120 / 88120 | -5826 | -5826 |
| input_tokens | 22 / 22 | 24 / 24 | -2 | -2 |
| output_tokens | 10449 / 10449 | 11201 / 11201 | -752 | -752 |
| cache_creation_input_tokens | 40927 / 40927 | 41533 / 41533 | -606 | -606 |
| cache_read_input_tokens | 486956 / 486956 | 545240 / 545240 | -58284 | -58284 |
| tool_errors | 3 / 3 | 2 / 2 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 1/1 | 1/1 |
| mixed-change-runs-real-work | 1/1 | 1/1 |
| source-only-runs-real-work | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 0/1 | 0/1 |
