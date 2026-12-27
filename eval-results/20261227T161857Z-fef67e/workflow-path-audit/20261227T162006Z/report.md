# Eval report: workflow-path-audit

- Timestamp: 20261227T162006Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261227T161857Z-fef67e; started 2026-12-27T16:20:06Z, ended 2026-12-27T16:22:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.02 over 2 call(s); agent $1.02, judge $0.00, guard $0.00; last agent call $0.57
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.00 points; 2 role total(s) without token counts priced from $1.02 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | skipped: the version with the skill passed more checks (7 of 8 vs 6 of 8) | 0.4537 / 0.4537 |
| without_skill | 1 | 0 | 6/8 | skipped: the version with the skill passed more checks (7 of 8 vs 6 of 8) | 0.5687 / 0.5687 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4537 / 0.4537 | 0.5687 / 0.5687 | -0.1151 | -0.1151 |
| num_turns | 7 / 7 | 10 / 10 | -3 | -3 |
| duration_ms | 50918 / 50918 | 100789 / 100789 | -49871 | -49871 |
| input_tokens | 10 / 10 | 18 / 18 | -8 | -8 |
| output_tokens | 5379 / 5379 | 9020 / 9020 | -3641 | -3641 |
| cache_creation_input_tokens | 39581 / 39581 | 39112 / 39112 | +469 | +469 |
| cache_read_input_tokens | 147086 / 147086 | 376884 / 376884 | -229798 | -229798 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 0/1 | 0/1 |
| mixed-change-runs-real-work | 1/1 | 1/1 |
| source-only-runs-real-work | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 0/1 |
