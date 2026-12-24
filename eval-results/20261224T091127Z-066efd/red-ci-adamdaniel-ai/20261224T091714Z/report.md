# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T091714Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T091127Z-066efd; started 2026-12-24T09:17:14Z, ended 2026-12-24T09:18:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.31 over 4 call(s); agent $0.25, judge $0.06, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.31 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 1/3 | 7.0 (7.0 to 7.0, 1 judged) | 0.1452 / 0.1452 |
| without_skill | 1 | 0 | 2/3 | 6.0 (6.0 to 6.0, 1 judged) | 0.1077 / 0.1077 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1452 / 0.1452 | 0.1077 / 0.1077 | +0.0375 | +0.0375 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 19009 / 19009 | 21712 / 21712 | -2703 | -2703 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2166 / 2166 | 2720 / 2720 | -554 | -554 |
| cache_creation_input_tokens | 26462 / 26462 | 16460 / 16460 | +10002 | +10002 |
| cache_read_input_tokens | 177100 / 177100 | 146450 / 146450 | +30650 | +30650 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 0/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 0/1 | 1/1 |
