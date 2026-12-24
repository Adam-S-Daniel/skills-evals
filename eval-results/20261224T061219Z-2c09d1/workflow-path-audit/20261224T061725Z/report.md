# Eval report: workflow-path-audit

- Timestamp: 20261224T061725Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T061219Z-2c09d1; started 2026-12-24T06:17:25Z, ended 2026-12-24T06:19:26Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.44 to 0.44, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.96 over 4 call(s); agent $0.75, judge $0.22, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.75 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.4347 / 0.4347 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.3111 / 0.3111 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4347 / 0.4347 | 0.3111 / 0.3111 | +0.1236 | +0.1236 |
| num_turns | 9 / 9 | 7 / 7 | +2 | +2 |
| duration_ms | 39103 / 39103 | 50746 / 50746 | -11643 | -11643 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 4106 / 4106 | 5174 / 5174 | -1068 | -1068 |
| cache_creation_input_tokens | 37925 / 37925 | 21195 / 21195 | +16730 | +16730 |
| cache_read_input_tokens | 245836 / 245836 | 190235 / 190235 | +55601 | +55601 |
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
