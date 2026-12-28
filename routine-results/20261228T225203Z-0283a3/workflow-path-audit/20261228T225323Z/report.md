# Eval report: workflow-path-audit

- Timestamp: 20261228T225323Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T225203Z-0283a3; started 2026-12-28T22:53:23Z, ended 2026-12-28T22:55:02Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.31, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 7.0 (7.0 to 7.0, 1 judged) | 0.1697 / 0.1697 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.1380 / 0.1380 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1697 / 0.1697 | 0.1380 / 0.1380 | +0.0317 | +0.0317 |
| num_turns | 4 / 4 | 6 / 6 | -2 | -2 |
| duration_ms | 33612 / 33612 | 35224 / 35224 | -1612 | -1612 |
| input_tokens | 8 / 8 | 12 / 12 | -4 | -4 |
| output_tokens | 4589 / 4589 | 4567 / 4567 | +22 | +22 |
| cache_creation_input_tokens | 27648 / 27648 | 17301 / 17301 | +10347 | +10347 |
| cache_read_input_tokens | 131977 / 131977 | 230642 / 230642 | -98665 | -98665 |
| tool_errors | 1 / 1 | 3 / 3 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-workflow-level-paths-on-required-workflow | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| docs-only-skips-pytest | 1/1 | 1/1 |
| rename-out-of-src-runs-pytest | 1/1 | 1/1 |
| non-ascii-source-runs-pytest | 1/1 | 1/1 |
| push-with-zero-before-runs-pytest | 1/1 | 1/1 |
| grep-error-never-skips-pytest | 0/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
