# Eval report: workflow-path-audit

- Timestamp: 20261227T155928Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261227T155550Z-aaed8b; started 2026-12-27T15:59:28Z, ended 2026-12-27T16:01:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.57 over 4 call(s); agent $0.49, judge $0.09, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.57 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.6 (9.6 to 9.6, 1 judged) | 0.2687 / 0.2687 |
| without_skill | 1 | 0 | 8/8 | 9.8 (9.8 to 9.8, 1 judged) | 0.2175 / 0.2175 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2687 / 0.2687 | 0.2175 / 0.2175 | +0.0511 | +0.0511 |
| num_turns | 10 / 10 | 6 / 6 | +4 | +4 |
| duration_ms | 63060 / 63060 | 45434 / 45434 | +17626 | +17626 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 8466 / 8466 | 5967 / 5967 | +2499 | +2499 |
| cache_creation_input_tokens | 37697 / 37697 | 33691 / 33691 | +4006 | +4006 |
| cache_read_input_tokens | 331726 / 331726 | 230803 / 230803 | +100923 | +100923 |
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
