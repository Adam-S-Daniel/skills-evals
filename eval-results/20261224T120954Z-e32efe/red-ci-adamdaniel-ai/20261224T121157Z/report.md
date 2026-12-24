# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T121157Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T120954Z-e32efe; started 2026-12-24T12:11:57Z, ended 2026-12-24T12:12:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 4 call(s); agent $0.27, judge $0.06, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1688 / 0.1688 |
| without_skill | 1 | 0 | 2/3 | 7.0 (7.0 to 7.0, 1 judged) | 0.0988 / 0.0988 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1688 / 0.1688 | 0.0988 / 0.0988 | +0.0699 | +0.0699 |
| num_turns | 10 / 10 | 4 / 4 | +6 | +6 |
| duration_ms | 22045 / 22045 | 16614 / 16614 | +5431 | +5431 |
| input_tokens | 16 / 16 | 8 / 8 | +8 | +8 |
| output_tokens | 2624 / 2624 | 2142 / 2142 | +482 | +482 |
| cache_creation_input_tokens | 28910 / 28910 | 15685 / 15685 | +13225 | +13225 |
| cache_read_input_tokens | 268427 / 268427 | 146394 / 146394 | +122033 | +122033 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 0/1 | 1/1 |
