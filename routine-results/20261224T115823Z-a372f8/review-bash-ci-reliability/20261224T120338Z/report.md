# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T120338Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T115823Z-a372f8; started 2026-12-24T12:03:38Z, ended 2026-12-24T12:06:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.96 over 4 call(s); agent $0.77, judge $0.19, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.77 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/6 | 1.9 (1.9 to 1.9, 1 judged) | 0.4740 / 0.4740 |
| without_skill | 1 | 0 | 6/6 | 7.5 (7.5 to 7.5, 1 judged) | 0.2924 / 0.2924 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4740 / 0.4740 | 0.2924 / 0.2924 | +0.1816 | +0.1816 |
| num_turns | 10 / 10 | 5 / 5 | +5 | +5 |
| duration_ms | 71982 / 71982 | 44537 / 44537 | +27445 | +27445 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 5864 / 5864 | 5152 / 5152 | +712 | +712 |
| cache_creation_input_tokens | 38548 / 38548 | 19160 / 19160 | +19388 | +19388 |
| cache_read_input_tokens | 241568 / 241568 | 180232 / 180232 | +61336 | +61336 |
| tool_errors | 4 / 4 | 1 / 1 | +3 | +3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 0/1 | 1/1 |
| failed-run-reports-conclusion | 0/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
