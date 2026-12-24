# Eval report: workflow-path-audit

- Timestamp: 20261224T045144Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T044828Z-8f0559; started 2026-12-24T04:51:44Z, ended 2026-12-24T04:53:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.05 over 4 call(s); agent $0.85, judge $0.21, guard $0.00; last agent call $0.39
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.85 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.6 (9.6 to 9.6, 1 judged) | 0.4546 / 0.4546 |
| without_skill | 1 | 0 | 8/8 | 8.2 (8.2 to 8.2, 1 judged) | 0.3918 / 0.3918 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4546 / 0.4546 | 0.3918 / 0.3918 | +0.0628 | +0.0628 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 46332 / 46332 | 58145 / 58145 | -11813 | -11813 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 4468 / 4468 | 6451 / 6451 | -1983 | -1983 |
| cache_creation_input_tokens | 39420 / 39420 | 26668 / 26668 | +12752 | +12752 |
| cache_read_input_tokens | 249152 / 249152 | 247181 / 247181 | +1971 | +1971 |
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
