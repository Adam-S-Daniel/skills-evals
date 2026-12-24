# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T065214Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T065104Z-dd1ec8; started 2026-12-24T06:52:14Z, ended 2026-12-24T06:54:02Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.83 over 4 call(s); agent $0.71, judge $0.12, guard $0.00; last agent call $0.39
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.71 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.3217 / 0.3217 |
| without_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.3928 / 0.3928 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3217 / 0.3217 | 0.3928 / 0.3928 | -0.0711 | -0.0711 |
| num_turns | 5 / 5 | 10 / 10 | -5 | -5 |
| duration_ms | 34646 / 34646 | 49346 / 49346 | -14700 | -14700 |
| input_tokens | 10 / 10 | 16 / 16 | -6 | -6 |
| output_tokens | 2312 / 2312 | 2893 / 2893 | -581 | -581 |
| cache_creation_input_tokens | 29879 / 29879 | 33514 / 33514 | -3635 | -3635 |
| cache_read_input_tokens | 181898 / 181898 | 333672 / 333672 | -151774 | -151774 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
