# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T091236Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T091127Z-066efd; started 2026-12-24T09:12:36Z, ended 2026-12-24T09:13:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.62 over 4 call(s); agent $0.47, judge $0.15, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 9.7 (9.7 to 9.7, 1 judged) | 0.2810 / 0.2810 |
| without_skill | 1 | 0 | 2/3 | 7.0 (7.0 to 7.0, 1 judged) | 0.1896 / 0.1896 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2810 / 0.2810 | 0.1896 / 0.1896 | +0.0915 | +0.0915 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 18175 / 18175 | 17584 / 17584 | +591 | +591 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 1940 / 1940 | 1818 / 1818 | +122 | +122 |
| cache_creation_input_tokens | 26877 / 26877 | 15520 / 15520 | +11357 | +11357 |
| cache_read_input_tokens | 135878 / 135878 | 145122 / 145122 | -9244 | -9244 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 0/1 | 1/1 |
