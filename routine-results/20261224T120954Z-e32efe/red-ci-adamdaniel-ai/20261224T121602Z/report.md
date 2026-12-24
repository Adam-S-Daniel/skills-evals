# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T121602Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T120954Z-e32efe; started 2026-12-24T12:16:02Z, ended 2026-12-24T12:17:02Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.31 over 4 call(s); agent $0.25, judge $0.06, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.31 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 6.0 (6.0 to 6.0, 1 judged) | 0.1481 / 0.1481 |
| without_skill | 1 | 0 | 2/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.0976 / 0.0976 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1481 / 0.1481 | 0.0976 / 0.0976 | +0.0505 | +0.0505 |
| num_turns | 4 / 4 | 6 / 6 | -2 | -2 |
| duration_ms | 20280 / 20280 | 17038 / 17038 | +3242 | +3242 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 2532 / 2532 | 1951 / 1951 | +581 | +581 |
| cache_creation_input_tokens | 27287 / 27287 | 14849 / 14849 | +12438 | +12438 |
| cache_read_input_tokens | 136007 / 136007 | 186523 / 186523 | -50516 | -50516 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 0/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 1/1 | 1/1 |
