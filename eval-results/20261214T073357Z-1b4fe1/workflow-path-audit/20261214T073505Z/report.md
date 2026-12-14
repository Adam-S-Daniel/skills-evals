# Eval report: workflow-path-audit

- Timestamp: 20261214T073505Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T073357Z-1b4fe1; started 2026-12-14T07:35:05Z, ended 2026-12-14T07:38:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.56 over 4 call(s); agent $1.32, judge $0.24, guard $0.00; last agent call $0.60
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.06 to 0.12); Fable meter 0.03 points

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5, claude-sonnet-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.7161 / 0.7161 |
| without_skill | 1 | 0 | 8/8 | 8.6 (8.6 to 8.6, 1 judged) | 0.6005 / 0.6005 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.7161 / 0.7161 | 0.6005 / 0.6005 | +0.1156 | +0.1156 |
| num_turns | 11 / 11 | 9 / 9 | +2 | +2 |
| duration_ms | 69409 / 69409 | 87389 / 87389 | -17980 | -17980 |
| input_tokens | 22 / 22 | 20 / 20 | +2 | +2 |
| output_tokens | 6096 / 6096 | 7576 / 7576 | -1480 | -1480 |
| cache_creation_input_tokens | 44453 / 44453 | 44316 / 44316 | +137 | +137 |
| cache_read_input_tokens | 491041 / 491041 | 423444 / 423444 | +67597 | +67597 |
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
