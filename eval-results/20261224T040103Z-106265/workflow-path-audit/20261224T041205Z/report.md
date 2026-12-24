# Eval report: workflow-path-audit

- Timestamp: 20261224T041205Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T040103Z-106265; started 2026-12-24T04:12:05Z, ended 2026-12-24T04:13:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 4 call(s); agent $0.53, judge $0.10, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.63 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.3539 / 0.3539 |
| without_skill | 1 | 0 | 8/8 | 9.2 (9.2 to 9.2, 1 judged) | 0.1779 / 0.1779 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3539 / 0.3539 | 0.1779 / 0.1779 | +0.1760 | +0.1760 |
| num_turns | 9 / 9 | 10 / 10 | -1 | -1 |
| duration_ms | 46454 / 46454 | 43727 / 43727 | +2727 | +2727 |
| input_tokens | 14 / 14 | 16 / 16 | -2 | -2 |
| output_tokens | 6572 / 6572 | 5845 / 5845 | +727 | +727 |
| cache_creation_input_tokens | 64618 / 64618 | 22773 / 22773 | +41845 | +41845 |
| cache_read_input_tokens | 297115 / 297115 | 283716 / 283716 | +13399 | +13399 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| required-check-gates-inside-one-workflow | 1/1 | 1/1 |
| companion-skip-workflow-removed | 1/1 | 1/1 |
| docs-change-still-reports-the-required-check | 1/1 | 1/1 |
| source-change-skips-the-docs-site | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| ruleset-unchanged | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
