# Eval report: workflow-path-audit

- Timestamp: 20261227T154402Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261227T153941Z-a4c8d4; started 2026-12-27T15:44:02Z, ended 2026-12-27T15:46:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.58 over 4 call(s); agent $0.47, judge $0.11, guard $0.00; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.58 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.6 (9.6 to 9.6, 1 judged) | 0.2613 / 0.2613 |
| without_skill | 1 | 0 | 8/8 | 9.4 (9.4 to 9.4, 1 judged) | 0.2107 / 0.2107 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2613 / 0.2613 | 0.2107 / 0.2107 | +0.0506 | +0.0506 |
| num_turns | 9 / 9 | 5 / 5 | +4 | +4 |
| duration_ms | 48508 / 48508 | 45812 / 45812 | +2696 | +2696 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 6323 / 6323 | 6026 / 6026 | +297 | +297 |
| cache_creation_input_tokens | 41678 / 41678 | 33148 / 33148 | +8530 | +8530 |
| cache_read_input_tokens | 313240 / 313240 | 178097 / 178097 | +135143 | +135143 |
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
