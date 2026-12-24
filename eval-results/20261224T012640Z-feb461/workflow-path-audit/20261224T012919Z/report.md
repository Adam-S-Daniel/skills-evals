# Eval report: workflow-path-audit

- Timestamp: 20261224T012919Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T012640Z-feb461; started 2026-12-24T01:29:19Z, ended 2026-12-24T01:30:52Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 4 call(s); agent $0.30, judge $0.10, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.40 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 8.6 (8.6 to 8.6, 1 judged) | 0.1761 / 0.1761 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.1279 / 0.1279 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1761 / 0.1761 | 0.1279 / 0.1279 | +0.0482 | +0.0482 |
| num_turns | 4 / 4 | 5 / 5 | -1 | -1 |
| duration_ms | 32335 / 32335 | 31898 / 31898 | +437 | +437 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 4858 / 4858 | 4446 / 4446 | +412 | +412 |
| cache_creation_input_tokens | 28574 / 28574 | 16214 / 16214 | +12360 | +12360 |
| cache_read_input_tokens | 131921 / 131921 | 185246 / 185246 | -53325 | -53325 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-workflow-level-paths-on-required-workflow | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| docs-only-skips-pytest | 1/1 | 1/1 |
| rename-out-of-src-runs-pytest | 1/1 | 1/1 |
| non-ascii-source-runs-pytest | 1/1 | 1/1 |
| push-with-zero-before-runs-pytest | 1/1 | 1/1 |
| grep-error-never-skips-pytest | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
