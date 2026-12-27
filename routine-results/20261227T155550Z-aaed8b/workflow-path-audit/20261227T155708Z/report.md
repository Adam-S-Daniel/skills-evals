# Eval report: workflow-path-audit

- Timestamp: 20261227T155708Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261227T155550Z-aaed8b; started 2026-12-27T15:57:08Z, ended 2026-12-27T15:59:27Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.03 over 4 call(s); agent $0.84, judge $0.19, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.84 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.4 (9.4 to 9.4, 1 judged) | 0.4399 / 0.4399 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.3981 / 0.3981 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4399 / 0.4399 | 0.3981 / 0.3981 | +0.0418 | +0.0418 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 46473 / 46473 | 66981 / 66981 | -20508 | -20508 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 5050 / 5050 | 5102 / 5102 | -52 | -52 |
| cache_creation_input_tokens | 38678 / 38678 | 33588 / 33588 | +5090 | +5090 |
| cache_read_input_tokens | 147353 / 147353 | 136623 / 136623 | +10730 | +10730 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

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
