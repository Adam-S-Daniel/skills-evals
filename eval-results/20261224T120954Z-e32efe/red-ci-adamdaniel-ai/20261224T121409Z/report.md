# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T121409Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T120954Z-e32efe; started 2026-12-24T12:14:09Z, ended 2026-12-24T12:15:05Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.32 over 4 call(s); agent $0.26, judge $0.06, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.32 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 10.0 (10.0 to 10.0, 1 judged) | 0.1450 / 0.1450 |
| without_skill | 1 | 0 | 3/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1108 / 0.1108 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1450 / 0.1450 | 0.1108 / 0.1108 | +0.0342 | +0.0342 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 15660 / 15660 | 24087 / 24087 | -8427 | -8427 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 2018 / 2018 | 3148 / 3148 | -1130 | -1130 |
| cache_creation_input_tokens | 26787 / 26787 | 16184 / 16184 | +10603 | +10603 |
| cache_read_input_tokens | 176646 / 176646 | 146003 / 146003 | +30643 | +30643 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 1/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 1/1 | 1/1 |
