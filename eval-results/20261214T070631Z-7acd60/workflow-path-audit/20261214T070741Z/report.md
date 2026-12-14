# Eval report: workflow-path-audit

- Timestamp: 20261214T070741Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T070631Z-7acd60; started 2026-12-14T07:07:41Z, ended 2026-12-14T07:10:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.67 over 4 call(s); agent $1.44, judge $0.23, guard $0.00; last agent call $0.85
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.07 to 0.13); Fable meter 0.03 points

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-opus-5-5, claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.4 (9.4 to 9.4, 1 judged) | 0.5942 / 0.5942 |
| without_skill | 1 | 0 | 8/8 | 8.2 (8.2 to 8.2, 1 judged) | 0.8456 / 0.8456 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5942 / 0.5942 | 0.8456 / 0.8456 | -0.2514 | -0.2514 |
| num_turns | 12 / 12 | 11 / 11 | +1 | +1 |
| duration_ms | 69611 / 69611 | 102868 / 102868 | -33257 | -33257 |
| input_tokens | 26 / 26 | 24 / 24 | +2 | +2 |
| output_tokens | 5910 / 5910 | 9740 / 9740 | -3830 | -3830 |
| cache_creation_input_tokens | 44707 / 44707 | 44727 / 44727 | -20 | -20 |
| cache_read_input_tokens | 548209 / 548209 | 526967 / 526967 | +21242 | +21242 |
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
