# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T122723Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T122136Z-a928b1; started 2026-12-24T12:27:23Z, ended 2026-12-24T12:28:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 4 call(s); agent $0.33, judge $0.06, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.1918 / 0.1918 |
| without_skill | 1 | 0 | 5/5 | 8.3 (8.3 to 8.3, 1 judged) | 0.1393 / 0.1393 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1918 / 0.1918 | 0.1393 / 0.1393 | +0.0525 | +0.0525 |
| num_turns | 15 / 15 | 7 / 7 | +8 | +8 |
| duration_ms | 47355 / 47355 | 28774 / 28774 | +18581 | +18581 |
| input_tokens | 18 / 18 | 14 / 14 | +4 | +4 |
| output_tokens | 3391 / 3391 | 3603 / 3603 | -212 | -212 |
| cache_creation_input_tokens | 30600 / 30600 | 18829 / 18829 | +11771 | +11771 |
| cache_read_input_tokens | 354561 / 354561 | 279066 / 279066 | +75495 | +75495 |
| tool_errors | 3 / 3 | 2 / 2 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
