# Eval report: workflow-path-audit

- Timestamp: 20261224T061633Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T061011Z-5e914a; started 2026-12-24T06:16:33Z, ended 2026-12-24T06:18:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.44 to 0.44, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.98 over 4 call(s); agent $0.72, judge $0.26, guard $0.00; last agent call $0.32
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.07 to 0.08); Fable meter 0.04 points; 2 role total(s) without token counts priced from $0.72 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.3948 / 0.3948 |
| without_skill | 1 | 0 | 8/8 | 8.6 (8.6 to 8.6, 1 judged) | 0.3232 / 0.3232 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3948 / 0.3948 | 0.3232 / 0.3232 | +0.0715 | +0.0715 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 39804 / 39804 | 56130 / 56130 | -16326 | -16326 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 4048 / 4048 | 5708 / 5708 | -1660 | -1660 |
| cache_creation_input_tokens | 34470 / 34470 | 20285 / 20285 | +14185 | +14185 |
| cache_read_input_tokens | 190033 / 190033 | 233807 / 233807 | -43774 | -43774 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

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
