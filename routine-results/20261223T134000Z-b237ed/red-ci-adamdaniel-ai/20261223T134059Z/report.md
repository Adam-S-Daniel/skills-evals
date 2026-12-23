# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261223T134059Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T134000Z-b237ed; started 2026-12-23T13:40:59Z, ended 2026-12-23T13:41:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.27, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.27 over 2 call(s); agent $0.27, judge $0.00, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.27 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | skipped: the version with the skill passed more checks (3 of 3 vs 2 of 3) | 0.1653 / 0.1653 |
| without_skill | 1 | 0 | 2/3 | skipped: the version with the skill passed more checks (3 of 3 vs 2 of 3) | 0.1071 / 0.1071 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1653 / 0.1653 | 0.1071 / 0.1071 | +0.0583 | +0.0583 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 27263 / 27263 | 19594 / 19594 | +7669 | +7669 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 2407 / 2407 | 2532 / 2532 | -125 | -125 |
| cache_creation_input_tokens | 29056 / 29056 | 16752 / 16752 | +12304 | +12304 |
| cache_read_input_tokens | 182835 / 182835 | 147190 / 147190 | +35645 | +35645 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 1/1 | 1/1 |
