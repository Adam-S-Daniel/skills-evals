# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T074708Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T074319Z-adae0d; started 2026-12-24T07:47:08Z, ended 2026-12-24T07:48:10Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.47 to 0.47, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.28 over 2 call(s); agent $0.28, judge $0.00, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.28 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | skipped: the version with the skill passed more checks (3 of 3 vs 1 of 3) | 0.1782 / 0.1782 |
| without_skill | 1 | 0 | 1/3 | skipped: the version with the skill passed more checks (3 of 3 vs 1 of 3) | 0.1067 / 0.1067 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1782 / 0.1782 | 0.1067 / 0.1067 | +0.0716 | +0.0716 |
| num_turns | 8 / 8 | 4 / 4 | +4 | +4 |
| duration_ms | 29652 / 29652 | 23341 / 23341 | +6311 | +6311 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 3794 / 3794 | 2729 / 2729 | +1065 | +1065 |
| cache_creation_input_tokens | 29502 / 29502 | 16197 / 16197 | +13305 | +13305 |
| cache_read_input_tokens | 222722 / 222722 | 145760 / 145760 | +76962 | +76962 |
| tool_errors | 3 / 3 | 1 / 1 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 1/1 | 0/1 |
