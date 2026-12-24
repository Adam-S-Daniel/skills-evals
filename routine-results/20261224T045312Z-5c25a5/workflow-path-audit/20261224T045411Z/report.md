# Eval report: workflow-path-audit

- Timestamp: 20261224T045411Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T045312Z-5c25a5; started 2026-12-24T04:54:11Z, ended 2026-12-24T04:56:36Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.42 to 0.42, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.13 over 4 call(s); agent $0.87, judge $0.26, guard $0.00; last agent call $0.38
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.87 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 9.0 (9.0 to 9.0, 1 judged) | 0.4937 / 0.4937 |
| without_skill | 1 | 0 | 12/12 | 8.4 (8.4 to 8.4, 1 judged) | 0.3784 / 0.3784 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4937 / 0.4937 | 0.3784 / 0.3784 | +0.1153 | +0.1153 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 53798 / 53798 | 54529 / 54529 | -731 | -731 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 5881 / 5881 | 6329 / 6329 | -448 | -448 |
| cache_creation_input_tokens | 41914 / 41914 | 25387 / 25387 | +16527 | +16527 |
| cache_read_input_tokens | 203593 / 203593 | 243222 / 243222 | -39629 | -39629 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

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
