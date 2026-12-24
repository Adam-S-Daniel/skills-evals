# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T101405Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T100916Z-1fda25; started 2026-12-24T10:14:05Z, ended 2026-12-24T10:14:58Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 2 call(s); agent $0.48, judge $0.00, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | skipped: the version with the skill passed more checks (2 of 3 vs 1 of 3) | 0.2903 / 0.2903 |
| without_skill | 1 | 0 | 1/3 | skipped: the version with the skill passed more checks (2 of 3 vs 1 of 3) | 0.1930 / 0.1930 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2903 / 0.2903 | 0.1930 / 0.1930 | +0.0973 | +0.0973 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 22132 / 22132 | 21167 / 21167 | +965 | +965 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2290 / 2290 | 1942 / 1942 | +348 | +348 |
| cache_creation_input_tokens | 27168 / 27168 | 15624 / 15624 | +11544 | +11544 |
| cache_read_input_tokens | 135797 / 135797 | 145662 / 145662 | -9865 | -9865 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 0/1 | 0/1 |
