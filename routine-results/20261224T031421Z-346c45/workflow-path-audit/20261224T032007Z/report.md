# Eval report: workflow-path-audit

- Timestamp: 20261224T032007Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031421Z-346c45; started 2026-12-24T03:20:07Z, ended 2026-12-24T03:22:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.18 over 4 call(s); agent $0.92, judge $0.25, guard $0.00; last agent call $0.38
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.92 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.4 (8.4 to 8.4, 1 judged) | 0.5482 / 0.5482 |
| without_skill | 1 | 0 | 12/12 | 8.4 (8.4 to 8.4, 1 judged) | 0.3767 / 0.3767 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5482 / 0.5482 | 0.3767 / 0.3767 | +0.1715 | +0.1715 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 58128 / 58128 | 60357 / 60357 | -2229 | -2229 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 7014 / 7014 | 6417 / 6417 | +597 | +597 |
| cache_creation_input_tokens | 44411 / 44411 | 25982 / 25982 | +18429 | +18429 |
| cache_read_input_tokens | 262688 / 262688 | 202105 / 202105 | +60583 | +60583 |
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
