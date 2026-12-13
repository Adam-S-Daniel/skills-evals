# Eval report: workflow-path-audit

- Timestamp: 20261213T171351Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T171245Z-0f0d84; started 2026-12-13T17:13:51Z, ended 2026-12-13T17:15:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 4 call(s); agent $0.37, judge $0.10, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | 9.4 (9.4 to 9.4, 1 judged) | 0.1889 / 0.1889 |
| without_skill | 1 | 0 | 11/11 | 9.0 (9.0 to 9.0, 1 judged) | 0.1793 / 0.1793 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1889 / 0.1889 | 0.1793 / 0.1793 | +0.0096 | +0.0096 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 24963 / 24963 | 24504 / 24504 | +459 | +459 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 2940 / 2940 | 2938 / 2938 | +2 | +2 |
| cache_creation_input_tokens | 33886 / 33886 | 32677 / 32677 | +1209 | +1209 |
| cache_read_input_tokens | 239320 / 239320 | 192056 / 192056 | +47264 | +47264 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| docs-change-still-reports-ci | 1/1 | 1/1 |
| readme-change-reports-ci-and-skips-docs | 1/1 | 1/1 |
| source-change-skips-docs | 1/1 | 1/1 |
| unit-reports-and-skips-on-docs-only | 1/1 | 1/1 |
| lint-reports-and-skips-on-readme-only | 1/1 | 1/1 |
| unit-runs-on-lockfile-bump | 1/1 | 1/1 |
| lint-runs-on-config-change | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
