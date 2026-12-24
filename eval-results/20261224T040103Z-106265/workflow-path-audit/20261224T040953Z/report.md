# Eval report: workflow-path-audit

- Timestamp: 20261224T040953Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T040103Z-106265; started 2026-12-24T04:09:53Z, ended 2026-12-24T04:12:04Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.98 over 4 call(s); agent $0.76, judge $0.22, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.76 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.4320 / 0.4320 |
| without_skill | 1 | 0 | 8/8 | 8.2 (8.2 to 8.2, 1 judged) | 0.3290 / 0.3290 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4320 / 0.4320 | 0.3290 / 0.3290 | +0.1030 | +0.1030 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 41990 / 41990 | 61028 / 61028 | -19038 | -19038 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4354 / 4354 | 5172 / 5172 | -818 | -818 |
| cache_creation_input_tokens | 38256 / 38256 | 23302 / 23302 | +14954 | +14954 |
| cache_read_input_tokens | 194103 / 194103 | 195619 / 195619 | -1516 | -1516 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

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
