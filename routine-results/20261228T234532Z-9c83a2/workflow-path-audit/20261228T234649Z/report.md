# Eval report: workflow-path-audit

- Timestamp: 20261228T234649Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T234532Z-9c83a2; started 2026-12-28T23:46:49Z, ended 2026-12-28T23:49:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.00 over 4 call(s); agent $0.79, judge $0.21, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.79 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 5.4 (5.4 to 5.4, 1 judged) | 0.4745 / 0.4745 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.3138 / 0.3138 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4745 / 0.4745 | 0.3138 / 0.3138 | +0.1607 | +0.1607 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 83702 / 83702 | 66998 / 66998 | +16704 | +16704 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 6986 / 6986 | 5697 / 5697 | +1289 | +1289 |
| cache_creation_input_tokens | 35805 / 35805 | 20309 / 20309 | +15496 | +15496 |
| cache_read_input_tokens | 241667 / 241667 | 186811 / 186811 | +54856 | +54856 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-workflow-level-paths-on-required-workflow | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| docs-only-skips-pytest | 0/1 | 1/1 |
| rename-out-of-src-runs-pytest | 1/1 | 1/1 |
| non-ascii-source-runs-pytest | 1/1 | 1/1 |
| push-with-zero-before-runs-pytest | 1/1 | 1/1 |
| grep-error-never-skips-pytest | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
