# Eval report: workflow-path-audit

- Timestamp: 20261213T183826Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T183717Z-846d77; started 2026-12-13T18:38:26Z, ended 2026-12-13T18:39:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.49 over 4 call(s); agent $0.38, judge $0.11, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/11 | 6.4 (6.4 to 6.4, 1 judged) | 0.1931 / 0.1931 |
| without_skill | 1 | 0 | 11/11 | 8.6 (8.6 to 8.6, 1 judged) | 0.1908 / 0.1908 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1931 / 0.1931 | 0.1908 / 0.1908 | +0.0023 | +0.0023 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 27411 / 27411 | 27210 / 27210 | +201 | +201 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 3163 / 3163 | 3173 / 3173 | -10 | -10 |
| cache_creation_input_tokens | 34342 / 34342 | 33751 / 33751 | +591 | +591 |
| cache_read_input_tokens | 240889 / 240889 | 240666 / 240666 | +223 | +223 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| docs-change-still-reports-ci | 1/1 | 1/1 |
| readme-change-reports-ci-and-skips-docs | 0/1 | 1/1 |
| source-change-skips-docs | 0/1 | 1/1 |
| unit-reports-and-skips-on-docs-only | 1/1 | 1/1 |
| lint-reports-and-skips-on-readme-only | 1/1 | 1/1 |
| unit-runs-on-lockfile-bump | 1/1 | 1/1 |
| lint-runs-on-config-change | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
