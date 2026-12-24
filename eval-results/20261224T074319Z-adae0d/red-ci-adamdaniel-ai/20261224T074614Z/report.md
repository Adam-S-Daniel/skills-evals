# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T074614Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T074319Z-adae0d; started 2026-12-24T07:46:14Z, ended 2026-12-24T07:47:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.47 to 0.47, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 2 call(s); agent $0.48, judge $0.00, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | skipped: the version with the skill passed more checks (2 of 3 vs 1 of 3) | 0.2960 / 0.2960 |
| without_skill | 1 | 0 | 1/3 | skipped: the version with the skill passed more checks (2 of 3 vs 1 of 3) | 0.1883 / 0.1883 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2960 / 0.2960 | 0.1883 / 0.1883 | +0.1077 | +0.1077 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 23181 / 23181 | 19936 / 19936 | +3245 | +3245 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2456 / 2456 | 1848 / 1848 | +608 | +608 |
| cache_creation_input_tokens | 27456 / 27456 | 15290 / 15290 | +12166 | +12166 |
| cache_read_input_tokens | 136055 / 136055 | 144990 / 144990 | -8935 | -8935 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 0/1 | 0/1 |
