# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T102435Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T102331Z-349061; started 2026-12-24T10:24:35Z, ended 2026-12-24T10:26:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.77 over 4 call(s); agent $0.63, judge $0.15, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.63 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.8 (8.8 to 8.8, 1 judged) | 0.3518 / 0.3518 |
| without_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.2760 / 0.2760 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3518 / 0.3518 | 0.2760 / 0.2760 | +0.0759 | +0.0759 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 30438 / 30438 | 27802 / 27802 | +2636 | +2636 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 3088 / 3088 | 3335 / 3335 | -247 | -247 |
| cache_creation_input_tokens | 32630 / 32630 | 22253 / 22253 | +10377 | +10377 |
| cache_read_input_tokens | 144973 / 144973 | 155933 / 155933 | -10960 | -10960 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 1/1 | 1/1 |
