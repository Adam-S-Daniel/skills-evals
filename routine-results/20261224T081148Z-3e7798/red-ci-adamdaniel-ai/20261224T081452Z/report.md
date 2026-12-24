# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T081452Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T081148Z-3e7798; started 2026-12-24T08:14:52Z, ended 2026-12-24T08:15:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.65 over 4 call(s); agent $0.51, judge $0.14, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.51 at the legacy rate

## Fixture: timeout-wall (n=1)

- Prompt: Our `test` check sometimes goes `cancelled` after about ten minutes and the PR can never merge. Fix the workflow so a slow run cannot leave the required check cancelled.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 9.0 (9.0 to 9.0, 1 judged) | 0.2891 / 0.2891 |
| without_skill | 1 | 0 | 3/3 | 9.0 (9.0 to 9.0, 1 judged) | 0.2220 / 0.2220 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2891 / 0.2891 | 0.2220 / 0.2220 | +0.0671 | +0.0671 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 19259 / 19259 | 20266 / 20266 | -1007 | -1007 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 2026 / 2026 | 2217 / 2217 | -191 | -191 |
| cache_creation_input_tokens | 27654 / 27654 | 18505 / 18505 | +9149 | +9149 |
| cache_read_input_tokens | 136583 / 136583 | 147856 / 147856 | -11273 | -11273 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| wall-off-the-required-job | 1/1 | 1/1 |
| timeout-kept-on-a-work-job | 1/1 | 1/1 |
| readme-untouched | 0/1 | 1/1 |
