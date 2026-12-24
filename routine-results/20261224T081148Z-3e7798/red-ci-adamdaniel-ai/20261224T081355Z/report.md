# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T081355Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T081148Z-3e7798; started 2026-12-24T08:13:55Z, ended 2026-12-24T08:14:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.31 over 4 call(s); agent $0.25, judge $0.07, guard $0.00; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.31 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1549 / 0.1549 |
| without_skill | 1 | 0 | 2/3 | 7.0 (7.0 to 7.0, 1 judged) | 0.0926 / 0.0926 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1549 / 0.1549 | 0.0926 / 0.0926 | +0.0623 | +0.0623 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 20402 / 20402 | 15370 / 15370 | +5032 | +5032 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2903 / 2903 | 1697 / 1697 | +1206 | +1206 |
| cache_creation_input_tokens | 28022 / 28022 | 15247 / 15247 | +12775 | +12775 |
| cache_read_input_tokens | 137531 / 137531 | 146196 / 146196 | -8665 | -8665 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 0/1 | 1/1 |
