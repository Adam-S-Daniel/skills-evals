# Eval report: workflow-path-audit

- Timestamp: 20261224T032402Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031858Z-0678b0; started 2026-12-24T03:24:02Z, ended 2026-12-24T03:26:23Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.38 to 0.38, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.04 over 4 call(s); agent $0.84, judge $0.20, guard $0.00; last agent call $0.38
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.84 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.8 (9.8 to 9.8, 1 judged) | 0.4612 / 0.4612 |
| without_skill | 1 | 0 | 8/8 | 8.4 (8.4 to 8.4, 1 judged) | 0.3754 / 0.3754 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4612 / 0.4612 | 0.3754 / 0.3754 | +0.0858 | +0.0858 |
| num_turns | 9 / 9 | 8 / 8 | +1 | +1 |
| duration_ms | 47061 / 47061 | 66958 / 66958 | -19897 | -19897 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 4967 / 4967 | 6160 / 6160 | -1193 | -1193 |
| cache_creation_input_tokens | 37865 / 37865 | 25406 / 25406 | +12459 | +12459 |
| cache_read_input_tokens | 294418 / 294418 | 244730 / 244730 | +49688 | +49688 |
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
