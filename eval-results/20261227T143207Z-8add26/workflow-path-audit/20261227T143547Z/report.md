# Eval report: workflow-path-audit

- Timestamp: 20261227T143547Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261227T143207Z-8add26; started 2026-12-27T14:35:47Z, ended 2026-12-27T14:37:45Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.88 to 0.88, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 2 call(s); agent $0.47, judge $0.00, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.2374 / 0.2374 |
| without_skill | 1 | 0 | 7/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.2288 / 0.2288 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2374 / 0.2374 | 0.2288 / 0.2288 | +0.0086 | +0.0086 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 54253 / 54253 | 52470 / 52470 | +1783 | +1783 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 7251 / 7251 | 6701 / 6701 | +550 | +550 |
| cache_creation_input_tokens | 35448 / 35448 | 34747 / 34747 | +701 | +701 |
| cache_read_input_tokens | 230460 / 230460 | 227956 / 227956 | +2504 | +2504 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 1/1 | 0/1 |
| mixed-change-runs-real-work | 1/1 | 1/1 |
| source-only-runs-real-work | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
