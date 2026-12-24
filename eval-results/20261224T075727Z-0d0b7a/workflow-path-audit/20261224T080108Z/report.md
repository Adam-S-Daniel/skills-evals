# Eval report: workflow-path-audit

- Timestamp: 20261224T080108Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T075727Z-0d0b7a; started 2026-12-24T08:01:08Z, ended 2026-12-24T08:03:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.01 over 4 call(s); agent $0.74, judge $0.27, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.04 points; 2 role total(s) without token counts priced from $0.74 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.4565 / 0.4565 |
| without_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.2853 / 0.2853 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4565 / 0.4565 | 0.2853 / 0.2853 | +0.1711 | +0.1711 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 58948 / 58948 | 47142 / 47142 | +11806 | +11806 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 5959 / 5959 | 5182 / 5182 | +777 | +777 |
| cache_creation_input_tokens | 37314 / 37314 | 18057 / 18057 | +19257 | +19257 |
| cache_read_input_tokens | 193755 / 193755 | 186043 / 186043 | +7712 | +7712 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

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
