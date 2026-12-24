# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T085334Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T084743Z-54e8d0; started 2026-12-24T08:53:34Z, ended 2026-12-24T08:54:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.34 over 4 call(s); agent $0.27, judge $0.07, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.34 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 9.0 (9.0 to 9.0, 1 judged) | 0.1482 / 0.1482 |
| without_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1236 / 0.1236 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1482 / 0.1482 | 0.1236 / 0.1236 | +0.0246 | +0.0246 |
| num_turns | 4 / 4 | 4 / 4 | 0 | 0 |
| duration_ms | 20447 / 20447 | 27476 / 27476 | -7029 | -7029 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 2631 / 2631 | 3893 / 3893 | -1262 | -1262 |
| cache_creation_input_tokens | 27076 / 27076 | 17499 / 17499 | +9577 | +9577 |
| cache_read_input_tokens | 135820 / 135820 | 146326 / 146326 | -10506 | -10506 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 1/1 | 1/1 |
