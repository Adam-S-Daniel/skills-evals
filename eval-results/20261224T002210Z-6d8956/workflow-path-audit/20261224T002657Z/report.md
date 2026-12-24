# Eval report: workflow-path-audit

- Timestamp: 20261224T002657Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T002210Z-6d8956; started 2026-12-24T00:26:57Z, ended 2026-12-24T00:28:50Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.55 over 4 call(s); agent $0.46, judge $0.09, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.55 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 8.4 (8.4 to 8.4, 1 judged) | 0.2418 / 0.2418 |
| without_skill | 1 | 0 | 8/8 | 9.4 (9.4 to 9.4, 1 judged) | 0.2188 / 0.2188 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2418 / 0.2418 | 0.2188 / 0.2188 | +0.0229 | +0.0229 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 46015 / 46015 | 45142 / 45142 | +873 | +873 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 5881 / 5881 | 6044 / 6044 | -163 | -163 |
| cache_creation_input_tokens | 39527 / 39527 | 33875 / 33875 | +5652 | +5652 |
| cache_read_input_tokens | 248428 / 248428 | 228813 / 228813 | +19615 | +19615 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 1/1 | 1/1 |
| mixed-change-runs-real-work | 1/1 | 1/1 |
| source-only-runs-real-work | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 0/1 | 1/1 |
