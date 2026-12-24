# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T065652Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T065104Z-dd1ec8; started 2026-12-24T06:56:52Z, ended 2026-12-24T06:58:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.35, judge $0.06, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.3 (8.3 to 8.3, 1 judged) | 0.1948 / 0.1948 |
| without_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.1526 / 0.1526 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1948 / 0.1948 | 0.1526 / 0.1526 | +0.0422 | +0.0422 |
| num_turns | 7 / 7 | 8 / 8 | -1 | -1 |
| duration_ms | 25621 / 25621 | 33784 / 33784 | -8163 | -8163 |
| input_tokens | 14 / 14 | 16 / 16 | -2 | -2 |
| output_tokens | 3119 / 3119 | 3685 / 3685 | -566 | -566 |
| cache_creation_input_tokens | 33909 / 33909 | 20693 / 20693 | +13216 | +13216 |
| cache_read_input_tokens | 279416 / 279416 | 329388 / 329388 | -49972 | -49972 |
| tool_errors | 3 / 3 | 2 / 2 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
