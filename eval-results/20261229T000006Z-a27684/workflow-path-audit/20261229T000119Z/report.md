# Eval report: workflow-path-audit

- Timestamp: 20261229T000119Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T000006Z-a27684; started 2026-12-29T00:01:19Z, ended 2026-12-29T00:04:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.19 over 4 call(s); agent $0.93, judge $0.26, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.93 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.4 (8.4 to 8.4, 1 judged) | 0.5223 / 0.5223 |
| without_skill | 1 | 0 | 12/12 | 8.8 (8.8 to 8.8, 1 judged) | 0.4028 / 0.4028 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5223 / 0.5223 | 0.4028 / 0.4028 | +0.1195 | +0.1195 |
| num_turns | 9 / 9 | 11 / 11 | -2 | -2 |
| duration_ms | 68801 / 68801 | 95149 / 95149 | -26348 | -26348 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 6228 / 6228 | 6944 / 6944 | -716 | -716 |
| cache_creation_input_tokens | 43156 / 43156 | 25858 / 25858 | +17298 | +17298 |
| cache_read_input_tokens | 262070 / 262070 | 285036 / 285036 | -22966 | -22966 |
| tool_errors | 2 / 2 | 3 / 3 | -1 | -1 |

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
