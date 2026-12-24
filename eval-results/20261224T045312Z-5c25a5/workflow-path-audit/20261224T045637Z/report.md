# Eval report: workflow-path-audit

- Timestamp: 20261224T045637Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T045312Z-5c25a5; started 2026-12-24T04:56:37Z, ended 2026-12-24T04:59:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.42 to 0.42, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.21 over 4 call(s); agent $0.93, judge $0.28, guard $0.00; last agent call $0.42
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.04 points; 2 role total(s) without token counts priced from $0.93 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.6 (8.6 to 8.6, 1 judged) | 0.5146 / 0.5146 |
| without_skill | 1 | 0 | 12/12 | 7.8 (7.8 to 7.8, 1 judged) | 0.4186 / 0.4186 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5146 / 0.5146 | 0.4186 / 0.4186 | +0.0960 | +0.0960 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 52838 / 52838 | 69708 / 69708 | -16870 | -16870 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 6243 / 6243 | 7535 / 7535 | -1292 | -1292 |
| cache_creation_input_tokens | 43601 / 43601 | 27297 / 27297 | +16304 | +16304 |
| cache_read_input_tokens | 204334 / 204334 | 247144 / 247144 | -42810 | -42810 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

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
