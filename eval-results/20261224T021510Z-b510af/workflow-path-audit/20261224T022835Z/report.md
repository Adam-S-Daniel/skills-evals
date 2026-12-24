# Eval report: workflow-path-audit

- Timestamp: 20261224T022835Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T021510Z-b510af; started 2026-12-24T02:28:35Z, ended 2026-12-24T02:30:31Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.35 to 0.35, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.58 over 4 call(s); agent $0.48, judge $0.10, guard $0.00; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.58 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.8 (9.8 to 9.8, 1 judged) | 0.2273 / 0.2273 |
| without_skill | 1 | 0 | 8/8 | 9.4 (9.4 to 9.4, 1 judged) | 0.2503 / 0.2503 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2273 / 0.2273 | 0.2503 / 0.2503 | -0.0230 | -0.0230 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 40692 / 40692 | 51786 / 51786 | -11094 | -11094 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 5655 / 5655 | 8246 / 8246 | -2591 | -2591 |
| cache_creation_input_tokens | 37753 / 37753 | 36193 / 36193 | +1560 | +1560 |
| cache_read_input_tokens | 197374 / 197374 | 230572 / 230572 | -33198 | -33198 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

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
