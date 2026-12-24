# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T121506Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T120954Z-e32efe; started 2026-12-24T12:15:06Z, ended 2026-12-24T12:16:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.57, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 2 call(s); agent $0.50, judge $0.00, guard $0.00; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | skipped: the version with the skill passed more checks (2 of 3 vs 1 of 3) | 0.2917 / 0.2917 |
| without_skill | 1 | 0 | 1/3 | skipped: the version with the skill passed more checks (2 of 3 vs 1 of 3) | 0.2119 / 0.2119 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2917 / 0.2917 | 0.2119 / 0.2119 | +0.0797 | +0.0797 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 21053 / 21053 | 26583 / 26583 | -5530 | -5530 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2351 / 2351 | 2767 / 2767 | -416 | -416 |
| cache_creation_input_tokens | 27183 / 27183 | 15966 / 15966 | +11217 | +11217 |
| cache_read_input_tokens | 135700 / 135700 | 144140 / 144140 | -8440 | -8440 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 0/1 | 0/1 |
