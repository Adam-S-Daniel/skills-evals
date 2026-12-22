# Eval report: workflow-path-audit

- Timestamp: 20261222T233654Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T233222Z-0e969b; started 2026-12-22T23:36:54Z, ended 2026-12-22T23:40:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.49 over 6 call(s); agent $0.38, judge $0.11, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.49 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=3)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 9/11 | 6.3 (6.2 to 6.4, 3 judged) | 0.1257 / 0.3770 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1257 / 0.1182 |
| num_turns | 6.7 / 6 |
| duration_ms | 50966.3 / 24831 |
| input_tokens | 13.3 / 12 |
| output_tokens | 3498.7 / 3100 |
| cache_creation_input_tokens | 18070 / 17860 |
| cache_read_input_tokens | 183571 / 158063 |
| tool_errors | 0.3 / 0 |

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
