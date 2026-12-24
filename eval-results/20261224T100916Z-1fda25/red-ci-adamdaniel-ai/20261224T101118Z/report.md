# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T101118Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T100916Z-1fda25; started 2026-12-24T10:11:18Z, ended 2026-12-24T10:12:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 4 call(s); agent $0.26, judge $0.07, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 8.4 (8.4 to 8.4, 1 judged) | 0.1531 / 0.1531 |
| without_skill | 1 | 0 | 2/3 | 5.0 (5.0 to 5.0, 1 judged) | 0.1073 / 0.1073 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1531 / 0.1531 | 0.1073 / 0.1073 | +0.0458 | +0.0458 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 21705 / 21705 | 20405 / 20405 | +1300 | +1300 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 2656 / 2656 | 2447 / 2447 | +209 | +209 |
| cache_creation_input_tokens | 28177 / 28177 | 16010 / 16010 | +12167 | +12167 |
| cache_read_input_tokens | 137959 / 137959 | 187207 / 187207 | -49248 | -49248 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 0/1 | 1/1 |
