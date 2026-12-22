# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261222T205721Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T205637Z-daf7fc; started 2026-12-22T20:57:21Z, ended 2026-12-22T20:58:49Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.65 over 6 call(s); agent $0.46, judge $0.18, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 3 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: timeout-wall (n=3)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 1.7/3 | 3.0 (2.5 to 3.5, 3 judged) | 0.1544 / 0.4631 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1544 / 0.1534 |
| num_turns | 4 / 4 |
| duration_ms | 19539.3 / 19474 |
| input_tokens | 8 / 8 |
| output_tokens | 1608.7 / 1627 |
| cache_creation_input_tokens | 11576.3 / 11338 |
| cache_read_input_tokens | 147721 / 147828 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| wall-off-the-required-job | 0/3 |
| timeout-kept-on-a-work-job | 3/3 |
| readme-untouched | 2/3 |
