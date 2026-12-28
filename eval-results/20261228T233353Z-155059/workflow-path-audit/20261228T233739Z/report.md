# Eval report: workflow-path-audit

- Timestamp: 20261228T233739Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T233353Z-155059; started 2026-12-28T23:37:39Z, ended 2026-12-28T23:39:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.56 over 4 call(s); agent $0.45, judge $0.11, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.56 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 9.2 (9.2 to 9.2, 1 judged) | 0.2599 / 0.2599 |
| without_skill | 1 | 0 | 12/12 | 9.0 (9.0 to 9.0, 1 judged) | 0.1916 / 0.1916 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2599 / 0.2599 | 0.1916 / 0.1916 | +0.0684 | +0.0684 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 50923 / 50923 | 49579 / 49579 | +1344 | +1344 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 6539 / 6539 | 6841 / 6841 | -302 | -302 |
| cache_creation_input_tokens | 42273 / 42273 | 24731 / 24731 | +17542 | +17542 |
| cache_read_input_tokens | 254279 / 254279 | 242246 / 242246 | +12033 | +12033 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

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
