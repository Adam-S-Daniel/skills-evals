# Eval report: workflow-path-audit

- Timestamp: 20261227T164255Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261227T163626Z-bf34e3; started 2026-12-27T16:42:55Z, ended 2026-12-27T16:46:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.9 to 0.9, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.33 over 4 call(s); agent $1.08, judge $0.25, guard $0.00; last agent call $0.64
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.11); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.08 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 9.4 (9.4 to 9.4, 1 judged) | 0.4418 / 0.4418 |
| without_skill | 1 | 0 | 7/8 | 8.2 (8.2 to 8.2, 1 judged) | 0.6396 / 0.6396 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4418 / 0.4418 | 0.6396 / 0.6396 | -0.1979 | -0.1979 |
| num_turns | 6 / 6 | 12 / 12 | -6 | -6 |
| duration_ms | 49487 / 49487 | 107972 / 107972 | -58485 | -58485 |
| input_tokens | 10 / 10 | 14 / 14 | -4 | -4 |
| output_tokens | 5278 / 5278 | 11621 / 11621 | -6343 | -6343 |
| cache_creation_input_tokens | 38337 / 38337 | 43533 / 43533 | -5196 | -5196 |
| cache_read_input_tokens | 147329 / 147329 | 294511 / 294511 | -147182 | -147182 |
| tool_errors | 0 / 0 | 4 / 4 | -4 | -4 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 0/1 | 1/1 |
| mixed-change-runs-real-work | 1/1 | 1/1 |
| source-only-runs-real-work | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 0/1 |
