# Eval report: workflow-path-audit

- Timestamp: 20261222T233300Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T233222Z-0e969b; started 2026-12-22T23:33:00Z, ended 2026-12-22T23:36:53Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.96 over 6 call(s); agent $0.72, judge $0.24, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.72 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=3)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 9/11 | 6.5 (5.6 to 7.2, 3 judged) | 0.2401 / 0.7204 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2401 / 0.2360 |
| num_turns | 6.7 / 7 |
| duration_ms | 65977.7 / 37412 |
| input_tokens | 12 / 12 |
| output_tokens | 3067.3 / 3089 |
| cache_creation_input_tokens | 18255 / 17677 |
| cache_read_input_tokens | 163445.3 / 163555 |
| tool_errors | 1 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| docs-change-still-reports-ci | 3/3 |
| readme-change-reports-ci-and-skips-docs | 3/3 |
| source-change-skips-docs | 3/3 |
| unit-reports-and-skips-on-docs-only | 0/3 |
| lint-reports-and-skips-on-readme-only | 0/3 |
| unit-runs-on-lockfile-bump | 3/3 |
| lint-runs-on-config-change | 3/3 |
| workflows-still-parse | 3/3 |
| event-only-workflows-unfiltered | 3/3 |
| rules-left-alone | 3/3 |
| project-files-unchanged | 3/3 |
