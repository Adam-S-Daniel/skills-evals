# Eval report: workflow-path-audit

- Timestamp: 20261224T103237Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T102552Z-671a14; started 2026-12-24T10:32:37Z, ended 2026-12-24T10:35:04Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.11 over 4 call(s); agent $0.89, judge $0.21, guard $0.00; last agent call $0.45
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.08 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.89 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 7.8 (7.8 to 7.8, 1 judged) | 0.4481 / 0.4481 |
| without_skill | 1 | 0 | 7/8 | 7.8 (7.8 to 7.8, 1 judged) | 0.4450 / 0.4450 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4481 / 0.4481 | 0.4450 / 0.4450 | +0.0030 | +0.0030 |
| num_turns | 7 / 7 | 8 / 8 | -1 | -1 |
| duration_ms | 53359 / 53359 | 62909 / 62909 | -9550 | -9550 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 4943 / 4943 | 5736 / 5736 | -793 | -793 |
| cache_creation_input_tokens | 38633 / 38633 | 35410 / 35410 | +3223 | +3223 |
| cache_read_input_tokens | 200406 / 200406 | 234798 / 234798 | -34392 | -34392 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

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
