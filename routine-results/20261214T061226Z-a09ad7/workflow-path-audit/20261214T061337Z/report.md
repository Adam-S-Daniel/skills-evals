# Eval report: workflow-path-audit

- Timestamp: 20261214T061337Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T061226Z-a09ad7; started 2026-12-14T06:13:37Z, ended 2026-12-14T06:17:05Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.46 over 4 call(s); agent $1.23, judge $0.23, guard $0.00; last agent call $0.64
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.06 to 0.11); Fable meter 0.03 points

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.8 (9.8 to 9.8, 1 judged) | 0.5887 / 0.5887 |
| without_skill | 1 | 0 | 8/8 | 8.4 (8.4 to 8.4, 1 judged) | 0.6409 / 0.6409 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5887 / 0.5887 | 0.6409 / 0.6409 | -0.0522 | -0.0522 |
| num_turns | 11 / 11 | 10 / 10 | +1 | +1 |
| duration_ms | 73412 / 73412 | 107140 / 107140 | -33728 | -33728 |
| input_tokens | 24 / 24 | 22 / 22 | +2 | +2 |
| output_tokens | 5935 / 5935 | 9183 / 9183 | -3248 | -3248 |
| cache_creation_input_tokens | 45214 / 45214 | 44045 / 44045 | +1169 | +1169 |
| cache_read_input_tokens | 496606 / 496606 | 475479 / 475479 | +21127 | +21127 |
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
