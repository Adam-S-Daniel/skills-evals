# Eval report: workflow-path-audit

- Timestamp: 20261224T041257Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T035847Z-9377db; started 2026-12-24T04:12:57Z, ended 2026-12-24T04:15:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 4 call(s); agent $0.50, judge $0.11, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.60 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/8 | 9.4 (9.4 to 9.4, 1 judged) | 0.2573 / 0.2573 |
| without_skill | 1 | 0 | 7/8 | 7.8 (7.8 to 7.8, 1 judged) | 0.2378 / 0.2378 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2573 / 0.2573 | 0.2378 / 0.2378 | +0.0195 | +0.0195 |
| num_turns | 10 / 10 | 7 / 7 | +3 | +3 |
| duration_ms | 51506 / 51506 | 52511 / 52511 | -1005 | -1005 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 6967 / 6967 | 7148 / 7148 | -181 | -181 |
| cache_creation_input_tokens | 39402 / 39402 | 35820 / 35820 | +3582 | +3582 |
| cache_read_input_tokens | 299770 / 299770 | 229988 / 229988 | +69782 | +69782 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 1/1 | 1/1 |
| mixed-change-runs-real-work | 0/1 | 1/1 |
| source-only-runs-real-work | 0/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 0/1 |
