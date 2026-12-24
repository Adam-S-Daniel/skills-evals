# Eval report: workflow-path-audit

- Timestamp: 20261224T021353Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T021246Z-a55089; started 2026-12-24T02:13:53Z, ended 2026-12-24T02:15:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.02 over 4 call(s); agent $0.81, judge $0.21, guard $0.00; last agent call $0.35
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.81 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.6 (9.6 to 9.6, 1 judged) | 0.4610 / 0.4610 |
| without_skill | 1 | 0 | 8/8 | 8.4 (8.4 to 8.4, 1 judged) | 0.3502 / 0.3502 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4610 / 0.4610 | 0.3502 / 0.3502 | +0.1108 | +0.1108 |
| num_turns | 9 / 9 | 6 / 6 | +3 | +3 |
| duration_ms | 40168 / 40168 | 53822 / 53822 | -13654 | -13654 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 4363 / 4363 | 5913 / 5913 | -1550 | -1550 |
| cache_creation_input_tokens | 40357 / 40357 | 23043 / 23043 | +17314 | +17314 |
| cache_read_input_tokens | 254199 / 254199 | 237757 / 237757 | +16442 | +16442 |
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
