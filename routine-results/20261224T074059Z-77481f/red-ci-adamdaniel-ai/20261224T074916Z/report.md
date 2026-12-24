# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T074916Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T074059Z-77481f; started 2026-12-24T07:49:16Z, ended 2026-12-24T07:50:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.47 to 0.48, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.35 over 4 call(s); agent $0.27, judge $0.08, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.35 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 7.5 (7.5 to 7.5, 1 judged) | 0.1679 / 0.1679 |
| without_skill | 1 | 0 | 2/3 | 9.3 (9.3 to 9.3, 1 judged) | 0.1037 / 0.1037 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1679 / 0.1679 | 0.1037 / 0.1037 | +0.0642 | +0.0642 |
| num_turns | 4 / 4 | 4 / 4 | 0 | 0 |
| duration_ms | 27444 / 27444 | 21812 / 21812 | +5632 | +5632 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 3955 / 3955 | 2751 / 2751 | +1204 | +1204 |
| cache_creation_input_tokens | 28683 / 28683 | 15403 / 15403 | +13280 | +13280 |
| cache_read_input_tokens | 135912 / 135912 | 145638 / 145638 | -9726 | -9726 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 0/1 | 0/1 |
