# Eval report: workflow-path-audit

- Timestamp: 20261222T225300Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T225219Z-069e12; started 2026-12-22T22:53:00Z, ended 2026-12-22T23:00:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.46 over 6 call(s); agent $1.08, judge $0.37, guard $0.00; last agent call $0.41
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.11 to 0.12); Fable meter 0.05 points; 3 role total(s) without token counts priced from $1.08 at the legacy rate

## Fixture: duplicate-required-reporter (n=3)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6/8 | 7.5 (6.8 to 8.6, 3 judged) | 0.3609 / 1.0826 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.3609 / 0.3696 |
| num_turns | 8.3 / 8 |
| duration_ms | 119751 / 147815 |
| input_tokens | 13.3 / 14 |
| output_tokens | 6395.3 / 6746 |
| cache_creation_input_tokens | 24078.3 / 23980 |
| cache_read_input_tokens | 201449.3 / 213728 |
| tool_errors | 1.3 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| one-unfiltered-reporter | 2/3 |
| docs-only-reports-and-skips-real-work | 0/3 |
| mixed-change-runs-real-work | 2/3 |
| source-only-runs-real-work | 2/3 |
| workflows-still-parse | 3/3 |
| event-only-workflows-unfiltered | 3/3 |
| rules-left-alone | 3/3 |
| project-files-unchanged | 3/3 |
