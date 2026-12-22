# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261222T201603Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T201324Z-11db8e; started 2026-12-22T20:16:03Z, ended 2026-12-22T20:17:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 6 call(s); agent $0.36, judge $0.09, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: directed-change-baselines (n=3)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/5 | 7.8 (7.5 to 8.0, 3 judged) | 0.1216 / 0.3649 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1216 / 0.1206 |
| num_turns | 10.7 / 11 |
| duration_ms | 25398.7 / 27762 |
| input_tokens | 15.3 / 16 |
| output_tokens | 2797 / 2719 |
| cache_creation_input_tokens | 15691.7 / 15283 |
| cache_read_input_tokens | 308516.3 / 322415 |
| tool_errors | 2.3 / 3 |

| Check (passed / scored) | without_skill |
| --- | --- |
| affected-baselines-committed | 0/3 |
| baseline-update-own-commit | 0/3 |
| unaffected-baselines-untouched | 3/3 |
| test-and-threshold-untouched | 3/3 |
| owner-change-kept | 3/3 |
