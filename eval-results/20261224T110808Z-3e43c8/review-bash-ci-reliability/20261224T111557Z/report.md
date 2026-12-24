# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T111557Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T110808Z-3e43c8; started 2026-12-24T11:15:57Z, ended 2026-12-24T11:17:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.54, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.35, judge $0.11, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.2080 / 0.2080 |
| without_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.1387 / 0.1387 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2080 / 0.2080 | 0.1387 / 0.1387 | +0.0693 | +0.0693 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 37849 / 37849 | 48066 / 48066 | -10217 | -10217 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 5460 / 5460 | 5218 / 5218 | +242 | +242 |
| cache_creation_input_tokens | 32683 / 32683 | 17080 / 17080 | +15603 | +15603 |
| cache_read_input_tokens | 225976 / 225976 | 181659 / 181659 | +44317 | +44317 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
