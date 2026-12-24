# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T101029Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T100916Z-1fda25; started 2026-12-24T10:10:29Z, ended 2026-12-24T10:11:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 2 call(s); agent $0.47, judge $0.00, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | skipped: the version with the skill passed more checks (3 of 3 vs 2 of 3) | 0.2792 / 0.2792 |
| without_skill | 1 | 0 | 2/3 | skipped: the version with the skill passed more checks (3 of 3 vs 2 of 3) | 0.1862 / 0.1862 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2792 / 0.2792 | 0.1862 / 0.1862 | +0.0930 | +0.0930 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 18247 / 18247 | 20372 / 20372 | -2125 | -2125 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 1845 / 1845 | 1878 / 1878 | -33 | -33 |
| cache_creation_input_tokens | 26883 / 26883 | 14962 / 14962 | +11921 | +11921 |
| cache_read_input_tokens | 136076 / 136076 | 144571 / 144571 | -8495 | -8495 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 0/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 1/1 | 1/1 |
