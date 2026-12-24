# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T121808Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T121656Z-b60b9f; started 2026-12-24T12:18:08Z, ended 2026-12-24T12:19:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.79 over 4 call(s); agent $0.66, judge $0.13, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.66 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 9.5 (9.5 to 9.5, 1 judged) | 0.3525 / 0.3525 |
| without_skill | 1 | 0 | 3/3 | 8.5 (8.5 to 8.5, 1 judged) | 0.3055 / 0.3055 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3525 / 0.3525 | 0.3055 / 0.3055 | +0.0470 | +0.0470 |
| num_turns | 6 / 6 | 8 / 8 | -2 | -2 |
| duration_ms | 26801 / 26801 | 40416 / 40416 | -13615 | -13615 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 3107 / 3107 | 3908 / 3908 | -801 | -801 |
| cache_creation_input_tokens | 32659 / 32659 | 23292 / 23292 | +9367 | +9367 |
| cache_read_input_tokens | 145192 / 145192 | 204800 / 204800 | -59608 | -59608 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 1/1 | 1/1 |
