# Eval report: workflow-path-audit

- Timestamp: 20261214T080226Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T080115Z-add983; started 2026-12-14T08:02:26Z, ended 2026-12-14T08:05:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.56 over 4 call(s); agent $1.34, judge $0.22, guard $0.00; last agent call $0.65
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.06 to 0.12); Fable meter 0.03 points

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5, claude-sonnet-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.6 (9.6 to 9.6, 1 judged) | 0.6914 / 0.6914 |
| without_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.6466 / 0.6466 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6914 / 0.6914 | 0.6466 / 0.6466 | +0.0448 | +0.0448 |
| num_turns | 9 / 9 | 9 / 9 | 0 | 0 |
| duration_ms | 59164 / 59164 | 107919 / 107919 | -48755 | -48755 |
| input_tokens | 20 / 20 | 20 / 20 | 0 | 0 |
| output_tokens | 5140 / 5140 | 9425 / 9425 | -4285 | -4285 |
| cache_creation_input_tokens | 46666 / 46666 | 45463 / 45463 | +1203 | +1203 |
| cache_read_input_tokens | 386924 / 386924 | 422613 / 422613 | -35689 | -35689 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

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
