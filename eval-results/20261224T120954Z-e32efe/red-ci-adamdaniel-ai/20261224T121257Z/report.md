# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T121257Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T120954Z-e32efe; started 2026-12-24T12:12:57Z, ended 2026-12-24T12:14:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.76 over 2 call(s); agent $0.76, judge $0.00, guard $0.00; last agent call $0.47
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.76 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | skipped: the version with the skill passed more checks (2 of 3 vs 1 of 3) | 0.2864 / 0.2864 |
| without_skill | 1 | 0 | 1/3 | skipped: the version with the skill passed more checks (2 of 3 vs 1 of 3) | 0.4725 / 0.4725 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2864 / 0.2864 | 0.4725 / 0.4725 | -0.1861 | -0.1861 |
| num_turns | 6 / 6 | 17 / 17 | -11 | -11 |
| duration_ms | 19319 / 19319 | 44161 / 44161 | -24842 | -24842 |
| input_tokens | 10 / 10 | 30 / 30 | -20 | -20 |
| output_tokens | 2108 / 2108 | 4222 / 4222 | -2114 | -2114 |
| cache_creation_input_tokens | 27118 / 27118 | 33152 / 33152 | -6034 | -6034 |
| cache_read_input_tokens | 136093 / 136093 | 613531 / 613531 | -477438 | -477438 |
| tool_errors | 1 / 1 | 5 / 5 | -4 | -4 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 0/1 | 0/1 |
