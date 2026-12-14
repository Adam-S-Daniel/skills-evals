# Eval report: workflow-path-audit

- Timestamp: 20261214T085658Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T085536Z-f1bfce; started 2026-12-14T08:56:58Z, ended 2026-12-14T09:00:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.55 over 4 call(s); agent $1.32, judge $0.24, guard $0.00; last agent call $0.79
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.06 to 0.12); Fable meter 0.03 points

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-opus-5-5, claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.2 (9.2 to 9.2, 1 judged) | 0.5268 / 0.5268 |
| without_skill | 1 | 0 | 8/8 | 7.8 (7.8 to 7.8, 1 judged) | 0.7884 / 0.7884 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5268 / 0.5268 | 0.7884 / 0.7884 | -0.2616 | -0.2616 |
| num_turns | 10 / 10 | 10 / 10 | 0 | 0 |
| duration_ms | 62130 / 62130 | 104241 / 104241 | -42111 | -42111 |
| input_tokens | 20 / 20 | 22 / 22 | -2 | -2 |
| output_tokens | 4811 / 4811 | 9090 / 9090 | -4279 | -4279 |
| cache_creation_input_tokens | 42023 / 42023 | 45436 / 45436 | -3413 | -3413 |
| cache_read_input_tokens | 428211 / 428211 | 484272 / 484272 | -56061 | -56061 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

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
