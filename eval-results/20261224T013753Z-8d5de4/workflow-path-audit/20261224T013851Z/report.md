# Eval report: workflow-path-audit

- Timestamp: 20261224T013851Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T013753Z-8d5de4; started 2026-12-24T01:38:51Z, ended 2026-12-24T01:41:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.61 over 4 call(s); agent $0.50, judge $0.10, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.61 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 8.4 (8.4 to 8.4, 1 judged) | 0.2232 / 0.2232 |
| without_skill | 1 | 0 | 7/8 | 7.6 (7.6 to 7.6, 1 judged) | 0.2813 / 0.2813 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2232 / 0.2232 | 0.2813 / 0.2813 | -0.0581 | -0.0581 |
| num_turns | 7 / 7 | 14 / 14 | -7 | -7 |
| duration_ms | 42536 / 42536 | 75802 / 75802 | -33266 | -33266 |
| input_tokens | 14 / 14 | 18 / 18 | -4 | -4 |
| output_tokens | 5791 / 5791 | 9157 / 9157 | -3366 | -3366 |
| cache_creation_input_tokens | 34383 / 34383 | 37791 / 37791 | -3408 | -3408 |
| cache_read_input_tokens | 277271 / 277271 | 385489 / 385489 | -108218 | -108218 |
| tool_errors | 0 / 0 | 3 / 3 | -3 | -3 |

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
