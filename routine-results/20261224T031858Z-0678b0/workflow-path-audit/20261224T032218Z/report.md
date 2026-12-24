# Eval report: workflow-path-audit

- Timestamp: 20261224T032218Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031858Z-0678b0; started 2026-12-24T03:22:18Z, ended 2026-12-24T03:24:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.38, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 4 call(s); agent $0.42, judge $0.09, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.2339 / 0.2339 |
| without_skill | 1 | 0 | 8/8 | 9.6 (9.6 to 9.6, 1 judged) | 0.1833 / 0.1833 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2339 / 0.2339 | 0.1833 / 0.1833 | +0.0507 | +0.0507 |
| num_turns | 9 / 9 | 11 / 11 | -2 | -2 |
| duration_ms | 43803 / 43803 | 40708 / 40708 | +3095 | +3095 |
| input_tokens | 14 / 14 | 18 / 18 | -4 | -4 |
| output_tokens | 5671 / 5671 | 5606 / 5606 | +65 | +65 |
| cache_creation_input_tokens | 38116 / 38116 | 23415 / 23415 | +14701 | +14701 |
| cache_read_input_tokens | 247350 / 247350 | 335230 / 335230 | -87880 | -87880 |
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
