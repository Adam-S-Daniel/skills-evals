# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T081558Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T081148Z-3e7798; started 2026-12-24T08:15:58Z, ended 2026-12-24T08:16:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.25 over 2 call(s); agent $0.25, judge $0.00, guard $0.00; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.25 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | skipped: the version with the skill passed more checks (3 of 3 vs 2 of 3) | 0.1536 / 0.1536 |
| without_skill | 1 | 0 | 2/3 | skipped: the version with the skill passed more checks (3 of 3 vs 2 of 3) | 0.0922 / 0.0922 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1536 / 0.1536 | 0.0922 / 0.0922 | +0.0615 | +0.0615 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 21881 / 21881 | 15762 / 15762 | +6119 | +6119 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2718 / 2718 | 1751 / 1751 | +967 | +967 |
| cache_creation_input_tokens | 28194 / 28194 | 15019 / 15019 | +13175 | +13175 |
| cache_read_input_tokens | 136504 / 136504 | 145599 / 145599 | -9095 | -9095 |
| tool_errors | 1 / 1 | 3 / 3 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 1/1 | 1/1 |
