# Eval report: workflow-path-audit

- Timestamp: 20261224T044931Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T044828Z-8f0559; started 2026-12-24T04:49:31Z, ended 2026-12-24T04:51:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.03 over 4 call(s); agent $0.81, judge $0.21, guard $0.00; last agent call $0.37
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.81 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.4423 / 0.4423 |
| without_skill | 1 | 0 | 8/8 | 8.4 (8.4 to 8.4, 1 judged) | 0.3685 / 0.3685 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4423 / 0.4423 | 0.3685 / 0.3685 | +0.0738 | +0.0738 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 46212 / 46212 | 54999 / 54999 | -8787 | -8787 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 4636 / 4636 | 5468 / 5468 | -832 | -832 |
| cache_creation_input_tokens | 38805 / 38805 | 26115 / 26115 | +12690 | +12690 |
| cache_read_input_tokens | 195422 / 195422 | 250673 / 250673 | -55251 | -55251 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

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
