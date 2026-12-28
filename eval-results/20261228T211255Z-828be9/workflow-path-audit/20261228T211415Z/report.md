# Eval report: workflow-path-audit

- Timestamp: 20261228T211415Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T211255Z-828be9; started 2026-12-28T21:14:15Z, ended 2026-12-28T21:15:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.02 to 0.02, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.31, judge $0.10, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 8.6 (8.6 to 8.6, 1 judged) | 0.1942 / 0.1942 |
| without_skill | 1 | 0 | 8/8 | 8.2 (8.2 to 8.2, 1 judged) | 0.1131 / 0.1131 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1942 / 0.1942 | 0.1131 / 0.1131 | +0.0811 | +0.0811 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 36784 / 36784 | 30263 / 30263 | +6521 | +6521 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4566 / 4566 | 3707 / 3707 | +859 | +859 |
| cache_creation_input_tokens | 33689 / 33689 | 15435 / 15435 | +18254 | +18254 |
| cache_read_input_tokens | 137674 / 137674 | 142880 / 142880 | -5206 | -5206 |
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
