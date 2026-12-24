# Eval report: workflow-path-audit

- Timestamp: 20261224T070612Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T070248Z-78c9e2; started 2026-12-24T07:06:12Z, ended 2026-12-24T07:08:05Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.96 over 4 call(s); agent $0.77, judge $0.19, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.77 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.8 (9.8 to 9.8, 1 judged) | 0.4752 / 0.4752 |
| without_skill | 1 | 0 | 8/8 | 8.4 (8.4 to 8.4, 1 judged) | 0.2936 / 0.2936 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4752 / 0.4752 | 0.2936 / 0.2936 | +0.1816 | +0.1816 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 49137 / 49137 | 41667 / 41667 | +7470 | +7470 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 5393 / 5393 | 4735 / 4735 | +658 | +658 |
| cache_creation_input_tokens | 39737 / 39737 | 20988 / 20988 | +18749 | +18749 |
| cache_read_input_tokens | 247084 / 247084 | 154787 / 154787 | +92297 | +92297 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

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
