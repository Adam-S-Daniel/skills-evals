# Eval report: workflow-path-audit

- Timestamp: 20261228T213754Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T213642Z-80499a; started 2026-12-28T21:37:54Z, ended 2026-12-28T21:40:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.03 to 0.03, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.61 over 4 call(s); agent $0.50, judge $0.11, guard $0.00; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.61 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 9.0 (9.0 to 9.0, 1 judged) | 0.2835 / 0.2835 |
| without_skill | 1 | 0 | 12/12 | 8.8 (8.8 to 8.8, 1 judged) | 0.2121 / 0.2121 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2835 / 0.2835 | 0.2121 / 0.2121 | +0.0714 | +0.0714 |
| num_turns | 11 / 11 | 7 / 7 | +4 | +4 |
| duration_ms | 53880 / 53880 | 55167 / 55167 | -1287 | -1287 |
| input_tokens | 20 / 20 | 14 / 14 | +6 | +6 |
| output_tokens | 7007 / 7007 | 7436 / 7436 | -429 | -429 |
| cache_creation_input_tokens | 42999 / 42999 | 27039 / 27039 | +15960 | +15960 |
| cache_read_input_tokens | 413925 / 413925 | 295441 / 295441 | +118484 | +118484 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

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
