# Eval report: workflow-path-audit

- Timestamp: 20261227T151207Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261227T151100Z-c3db62; started 2026-12-27T15:12:07Z, ended 2026-12-27T15:14:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.88 to 0.88, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.56 over 4 call(s); agent $0.45, judge $0.11, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.56 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.2200 / 0.2200 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.2285 / 0.2285 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2200 / 0.2200 | 0.2285 / 0.2285 | -0.0086 | -0.0086 |
| num_turns | 6 / 6 | 7 / 7 | -1 | -1 |
| duration_ms | 45275 / 45275 | 48208 / 48208 | -2933 | -2933 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 6133 / 6133 | 6625 / 6625 | -492 | -492 |
| cache_creation_input_tokens | 33947 / 33947 | 33672 / 33672 | +275 | +275 |
| cache_read_input_tokens | 228455 / 228455 | 275776 / 275776 | -47321 | -47321 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 1/1 | 1/1 |
| mixed-change-runs-real-work | 1/1 | 1/1 |
| source-only-runs-real-work | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
