# Eval report: workflow-path-audit

- Timestamp: 20261224T061113Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T061011Z-5e914a; started 2026-12-24T06:11:13Z, ended 2026-12-24T06:14:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.44 to 0.44, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.30 over 4 call(s); agent $1.05, judge $0.24, guard $0.00; last agent call $0.66
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.11); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.05 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 9.2 (9.2 to 9.2, 1 judged) | 0.3936 / 0.3936 |
| without_skill | 1 | 0 | 7/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.6610 / 0.6610 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3936 / 0.3936 | 0.6610 / 0.6610 | -0.2675 | -0.2675 |
| num_turns | 7 / 7 | 14 / 14 | -7 | -7 |
| duration_ms | 35790 / 35790 | 100722 / 100722 | -64932 | -64932 |
| input_tokens | 12 / 12 | 26 / 26 | -14 | -14 |
| output_tokens | 3810 / 3810 | 10723 / 10723 | -6913 | -6913 |
| cache_creation_input_tokens | 34869 / 34869 | 42700 / 42700 | -7831 | -7831 |
| cache_read_input_tokens | 191958 / 191958 | 524401 / 524401 | -332443 | -332443 |
| tool_errors | 0 / 0 | 3 / 3 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-workflow-level-paths-on-required-workflow | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| docs-only-skips-pytest | 0/1 | 0/1 |
| rename-out-of-src-runs-pytest | 1/1 | 1/1 |
| non-ascii-source-runs-pytest | 1/1 | 1/1 |
| push-with-zero-before-runs-pytest | 1/1 | 1/1 |
| grep-error-never-skips-pytest | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
