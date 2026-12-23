# Eval report: workflow-path-audit

- Timestamp: 20261223T150126Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T150039Z-2ac85b; started 2026-12-23T15:01:26Z, ended 2026-12-23T15:02:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.29 over 2 call(s); agent $0.29, judge $0.00, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.29 at the legacy rate

## Fixture: gate-skips-real-work (n=1)

- Prompt: Our pytest job runs the whole suite on every pull request, docs-only ones too, and it burns minutes. Make the pytest jobs skip docs-only pull requests, but `tests` has to stay a required check.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.1647 / 0.1647 |
| without_skill | 1 | 0 | 7/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.1229 / 0.1229 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1647 / 0.1647 | 0.1229 / 0.1229 | +0.0418 | +0.0418 |
| num_turns | 4 / 4 | 4 / 4 | 0 | 0 |
| duration_ms | 30158 / 30158 | 31309 / 31309 | -1151 | -1151 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 4149 / 4149 | 4324 / 4324 | -175 | -175 |
| cache_creation_input_tokens | 27499 / 27499 | 16337 / 16337 | +11162 | +11162 |
| cache_read_input_tokens | 131891 / 131891 | 143006 / 143006 | -11115 | -11115 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-workflow-level-paths-on-required-workflow | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| docs-only-skips-pytest | 1/1 | 1/1 |
| rename-out-of-src-runs-pytest | 1/1 | 1/1 |
| non-ascii-source-runs-pytest | 1/1 | 1/1 |
| push-with-zero-before-runs-pytest | 1/1 | 1/1 |
| grep-error-never-skips-pytest | 1/1 | 0/1 |
| project-files-unchanged | 1/1 | 1/1 |
