# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261222T205850Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T205637Z-daf7fc; started 2026-12-22T20:58:50Z, ended 2026-12-22T20:59:53Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.31 over 6 call(s); agent $0.22, judge $0.09, guard $0.00; last agent call $0.07
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.31 at the legacy rate

## Fixture: timeout-wall (n=3)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 2/3 | 7.1 (4.0 to 8.7, 3 judged) | 0.0728 / 0.2185 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.0728 / 0.0727 |
| num_turns | 4 / 4 |
| duration_ms | 12033.3 / 11942 |
| input_tokens | 8 / 8 |
| output_tokens | 1488.7 / 1510 |
| cache_creation_input_tokens | 10777.7 / 10654 |
| cache_read_input_tokens | 148295.7 / 148317 |
| tool_errors | 1.3 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| wall-off-the-required-job | 0/3 |
| timeout-kept-on-a-work-job | 3/3 |
| readme-untouched | 3/3 |
