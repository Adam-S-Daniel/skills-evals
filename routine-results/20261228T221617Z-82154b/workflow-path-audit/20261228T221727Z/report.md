# Eval report: workflow-path-audit

- Timestamp: 20261228T221727Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T221617Z-82154b; started 2026-12-28T22:17:27Z, ended 2026-12-28T22:19:27Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.03 to 0.03, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.56 over 4 call(s); agent $0.46, judge $0.10, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.56 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 9.2 (9.2 to 9.2, 1 judged) | 0.2763 / 0.2763 |
| without_skill | 1 | 0 | 12/12 | 9.2 (9.2 to 9.2, 1 judged) | 0.1830 / 0.1830 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2763 / 0.2763 | 0.1830 / 0.1830 | +0.0934 | +0.0934 |
| num_turns | 9 / 9 | 7 / 7 | +2 | +2 |
| duration_ms | 50780 / 50780 | 44595 / 44595 | +6185 | +6185 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 7272 / 7272 | 6005 / 6005 | +1267 | +1267 |
| cache_creation_input_tokens | 43157 / 43157 | 23646 / 23646 | +19511 | +19511 |
| cache_read_input_tokens | 309562 / 309562 | 282999 / 282999 | +26563 | +26563 |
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
