# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261223T133000Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T132857Z-bd9a7b; started 2026-12-23T13:30:00Z, ended 2026-12-23T13:31:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.27, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.38 over 4 call(s); agent $0.33, judge $0.05, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.38 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.1781 / 0.1781 |
| without_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.1473 / 0.1473 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1781 / 0.1781 | 0.1473 / 0.1473 | +0.0308 | +0.0308 |
| num_turns | 7 / 7 | 15 / 15 | -8 | -8 |
| duration_ms | 26165 / 26165 | 39821 / 39821 | -13656 | -13656 |
| input_tokens | 14 / 14 | 20 / 20 | -6 | -6 |
| output_tokens | 2803 / 2803 | 3279 / 3279 | -476 | -476 |
| cache_creation_input_tokens | 30747 / 30747 | 18507 / 18507 | +12240 | +12240 |
| cache_read_input_tokens | 270609 / 270609 | 404652 / 404652 | -134043 | -134043 |
| tool_errors | 1 / 1 | 4 / 4 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
