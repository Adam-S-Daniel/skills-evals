# Eval report: workflow-path-audit

- Timestamp: 20261224T031522Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031421Z-346c45; started 2026-12-24T03:15:22Z, ended 2026-12-24T03:18:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.17 over 4 call(s); agent $0.91, judge $0.26, guard $0.00; last agent call $0.39
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.91 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.0 (8.0 to 8.0, 1 judged) | 0.5183 / 0.5183 |
| without_skill | 1 | 0 | 12/12 | 8.4 (8.4 to 8.4, 1 judged) | 0.3907 / 0.3907 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5183 / 0.5183 | 0.3907 / 0.3907 | +0.1276 | +0.1276 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 66713 / 66713 | 65072 / 65072 | +1641 | +1641 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 7295 / 7295 | 6838 / 6838 | +457 | +457 |
| cache_creation_input_tokens | 41458 / 41458 | 25599 / 25599 | +15859 | +15859 |
| cache_read_input_tokens | 203485 / 203485 | 245746 / 245746 | -42261 | -42261 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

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
