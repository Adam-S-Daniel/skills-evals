# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T124433Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T123918Z-a23e77; started 2026-12-24T12:44:33Z, ended 2026-12-24T12:47:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.03 over 4 call(s); agent $0.78, judge $0.26, guard $0.00; last agent call $0.32
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.78 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 7.6 (7.6 to 7.6, 1 judged) | 0.4570 / 0.4570 |
| without_skill | 1 | 0 | 6/6 | 4.6 (4.6 to 4.6, 1 judged) | 0.3186 / 0.3186 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4570 / 0.4570 | 0.3186 / 0.3186 | +0.1384 | +0.1384 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 63943 / 63943 | 64223 / 64223 | -280 | -280 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 6729 / 6729 | 5979 / 5979 | +750 | +750 |
| cache_creation_input_tokens | 34704 / 34704 | 19295 / 19295 | +15409 | +15409 |
| cache_read_input_tokens | 223619 / 223619 | 222993 / 222993 | +626 | +626 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
