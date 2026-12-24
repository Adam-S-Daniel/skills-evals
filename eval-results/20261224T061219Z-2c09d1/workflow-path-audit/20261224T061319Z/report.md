# Eval report: workflow-path-audit

- Timestamp: 20261224T061319Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T061219Z-2c09d1; started 2026-12-24T06:13:19Z, ended 2026-12-24T06:15:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.44 to 0.44, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.00 over 4 call(s); agent $0.80, judge $0.20, guard $0.00; last agent call $0.36
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.80 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.4370 / 0.4370 |
| without_skill | 1 | 0 | 8/8 | 9.2 (9.2 to 9.2, 1 judged) | 0.3636 / 0.3636 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4370 / 0.4370 | 0.3636 / 0.3636 | +0.0734 | +0.0734 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 39923 / 39923 | 54725 / 54725 | -14802 | -14802 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 4110 / 4110 | 5802 / 5802 | -1692 | -1692 |
| cache_creation_input_tokens | 38168 / 38168 | 24862 / 24862 | +13306 | +13306 |
| cache_read_input_tokens | 246815 / 246815 | 243056 / 243056 | +3759 | +3759 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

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
