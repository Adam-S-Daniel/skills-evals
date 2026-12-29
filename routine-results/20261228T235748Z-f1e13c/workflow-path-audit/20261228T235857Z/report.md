# Eval report: workflow-path-audit

- Timestamp: 20261228T235857Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T235748Z-f1e13c; started 2026-12-28T23:58:57Z, ended 2026-12-29T00:01:31Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.00 over 4 call(s); agent $0.74, judge $0.26, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.04 points; 2 role total(s) without token counts priced from $0.74 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.4120 / 0.4120 |
| without_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.3320 / 0.3320 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4120 / 0.4120 | 0.3320 / 0.3320 | +0.0800 | +0.0800 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 42241 / 42241 | 65132 / 65132 | -22891 | -22891 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 4126 / 4126 | 5733 / 5733 | -1607 | -1607 |
| cache_creation_input_tokens | 35140 / 35140 | 21278 / 21278 | +13862 | +13862 |
| cache_read_input_tokens | 241699 / 241699 | 235400 / 235400 | +6299 | +6299 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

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
