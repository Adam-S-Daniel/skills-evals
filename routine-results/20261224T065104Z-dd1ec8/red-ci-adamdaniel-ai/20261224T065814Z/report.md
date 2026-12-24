# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T065814Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T065104Z-dd1ec8; started 2026-12-24T06:58:14Z, ended 2026-12-24T07:00:10Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.87 over 4 call(s); agent $0.75, judge $0.12, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.75 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.4656 / 0.4656 |
| without_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.2870 / 0.2870 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4656 / 0.4656 | 0.2870 / 0.2870 | +0.1785 | +0.1785 |
| num_turns | 10 / 10 | 12 / 12 | -2 | -2 |
| duration_ms | 42784 / 42784 | 50518 / 50518 | -7734 | -7734 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 2344 / 2344 | 3145 / 3145 | -801 | -801 |
| cache_creation_input_tokens | 44297 / 44297 | 21014 / 21014 | +23283 | +23283 |
| cache_read_input_tokens | 321274 / 321274 | 279811 / 279811 | +41463 | +41463 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
