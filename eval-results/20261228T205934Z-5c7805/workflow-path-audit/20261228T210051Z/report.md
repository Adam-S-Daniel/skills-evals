# Eval report: workflow-path-audit

- Timestamp: 20261228T210051Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T205934Z-5c7805; started 2026-12-28T21:00:51Z, ended 2026-12-28T21:02:41Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.02 to 0.02, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.34, judge $0.11, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 8.4 (8.4 to 8.4, 1 judged) | 0.2187 / 0.2187 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.1213 / 0.1213 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2187 / 0.2187 | 0.1213 / 0.1213 | +0.0974 | +0.0974 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 46768 / 46768 | 30876 / 30876 | +15892 | +15892 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 5294 / 5294 | 4299 / 4299 | +995 | +995 |
| cache_creation_input_tokens | 36683 / 36683 | 15997 / 15997 | +20686 | +20686 |
| cache_read_input_tokens | 189560 / 189560 | 142977 / 142977 | +46583 | +46583 |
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
