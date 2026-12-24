# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T084856Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T084743Z-54e8d0; started 2026-12-24T08:48:56Z, ended 2026-12-24T08:50:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.86 over 4 call(s); agent $0.71, judge $0.15, guard $0.00; last agent call $0.32
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.71 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.7 (8.7 to 8.7, 1 judged) | 0.3885 / 0.3885 |
| without_skill | 1 | 0 | 3/3 | 8.5 (8.5 to 8.5, 1 judged) | 0.3237 / 0.3237 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3885 / 0.3885 | 0.3237 / 0.3237 | +0.0648 | +0.0648 |
| num_turns | 7 / 7 | 8 / 8 | -1 | -1 |
| duration_ms | 37952 / 37952 | 43384 / 43384 | -5432 | -5432 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 4005 / 4005 | 4318 / 4318 | -313 | -313 |
| cache_creation_input_tokens | 33747 / 33747 | 23393 / 23393 | +10354 | +10354 |
| cache_read_input_tokens | 191870 / 191870 | 250924 / 250924 | -59054 | -59054 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 1/1 | 1/1 |
