# Eval report: workflow-path-audit

- Timestamp: 20261224T031952Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031858Z-0678b0; started 2026-12-24T03:19:52Z, ended 2026-12-24T03:22:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.18 over 4 call(s); agent $0.97, judge $0.21, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.97 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.6 (9.6 to 9.6, 1 judged) | 0.6310 / 0.6310 |
| without_skill | 1 | 0 | 8/8 | 8.6 (8.6 to 8.6, 1 judged) | 0.3344 / 0.3344 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6310 / 0.6310 | 0.3344 / 0.3344 | +0.2966 | +0.2966 |
| num_turns | 13 / 13 | 6 / 6 | +7 | +7 |
| duration_ms | 68028 / 68028 | 48893 / 48893 | +19135 | +19135 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 4710 / 4710 | 5124 / 5124 | -414 | -414 |
| cache_creation_input_tokens | 59858 / 59858 | 23988 / 23988 | +35870 | +35870 |
| cache_read_input_tokens | 289580 / 289580 | 200129 / 200129 | +89451 | +89451 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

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
