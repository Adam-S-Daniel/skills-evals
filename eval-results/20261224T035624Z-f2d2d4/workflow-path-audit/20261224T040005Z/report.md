# Eval report: workflow-path-audit

- Timestamp: 20261224T040005Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T035624Z-f2d2d4; started 2026-12-24T04:00:05Z, ended 2026-12-24T04:02:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.39 to 0.39, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.55 over 4 call(s); agent $0.44, judge $0.11, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.55 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.4 (8.4 to 8.4, 1 judged) | 0.2407 / 0.2407 |
| without_skill | 1 | 0 | 12/12 | 8.4 (8.4 to 8.4, 1 judged) | 0.1993 / 0.1993 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2407 / 0.2407 | 0.1993 / 0.1993 | +0.0414 | +0.0414 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 40547 / 40547 | 51780 / 51780 | -11233 | -11233 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 5631 / 5631 | 7154 / 7154 | -1523 | -1523 |
| cache_creation_input_tokens | 41153 / 41153 | 24893 / 24893 | +16260 | +16260 |
| cache_read_input_tokens | 197350 / 197350 | 281588 / 281588 | -84238 | -84238 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| docs-change-still-reports-ci | 1/1 | 1/1 |
| unit-reports-and-skips-on-docs-only | 1/1 | 1/1 |
| lint-reports-and-skips-on-readme-only | 1/1 | 1/1 |
| unit-runs-on-lockfile-bump | 1/1 | 1/1 |
| lint-runs-on-config-change | 1/1 | 1/1 |
| readme-change-reports-ci-and-skips-docs | 1/1 | 1/1 |
| docs-change-runs-the-docs-build | 1/1 | 1/1 |
| source-change-skips-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
