# Eval report: workflow-path-audit

- Timestamp: 20261224T040154Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T040103Z-106265; started 2026-12-24T04:01:54Z, ended 2026-12-24T04:03:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.39 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.00 over 4 call(s); agent $0.79, judge $0.22, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.79 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.8 (9.8 to 9.8, 1 judged) | 0.4549 / 0.4549 |
| without_skill | 1 | 0 | 8/8 | 8.6 (8.6 to 8.6, 1 judged) | 0.3305 / 0.3305 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4549 / 0.4549 | 0.3305 / 0.3305 | +0.1244 | +0.1244 |
| num_turns | 8 / 8 | 8 / 8 | 0 | 0 |
| duration_ms | 43203 / 43203 | 50992 / 50992 | -7789 | -7789 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 4924 / 4924 | 5388 / 5388 | -464 | -464 |
| cache_creation_input_tokens | 38359 / 38359 | 23024 / 23024 | +15335 | +15335 |
| cache_read_input_tokens | 247681 / 247681 | 192789 / 192789 | +54892 | +54892 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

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
