# Eval report: workflow-path-audit

- Timestamp: 20261227T160139Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261227T155550Z-aaed8b; started 2026-12-27T16:01:39Z, ended 2026-12-27T16:04:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.22 over 4 call(s); agent $1.02, judge $0.21, guard $0.00; last agent call $0.43
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.02 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.8 (9.8 to 9.8, 1 judged) | 0.5840 / 0.5840 |
| without_skill | 1 | 0 | 8/8 | 9.8 (9.8 to 9.8, 1 judged) | 0.4323 / 0.4323 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5840 / 0.5840 | 0.4323 / 0.4323 | +0.1517 | +0.1517 |
| num_turns | 14 / 14 | 5 / 5 | +9 | +9 |
| duration_ms | 108052 / 108052 | 51848 / 51848 | +56204 | +56204 |
| input_tokens | 18 / 18 | 10 / 10 | +8 | +8 |
| output_tokens | 8595 / 8595 | 5254 / 5254 | +3341 | +3341 |
| cache_creation_input_tokens | 42594 / 42594 | 36330 / 36330 | +6264 | +6264 |
| cache_read_input_tokens | 356514 / 356514 | 182854 / 182854 | +173660 | +173660 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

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
