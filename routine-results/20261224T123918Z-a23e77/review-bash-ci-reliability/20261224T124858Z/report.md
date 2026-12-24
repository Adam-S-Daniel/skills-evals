# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T124858Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T123918Z-a23e77; started 2026-12-24T12:48:58Z, ended 2026-12-24T12:52:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.09 over 4 call(s); agent $0.84, judge $0.25, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.84 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.6 (4.6 to 4.6, 1 judged) | 0.4382 / 0.4382 |
| without_skill | 1 | 0 | 6/6 | 7.5 (7.5 to 7.5, 1 judged) | 0.4020 / 0.4020 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4382 / 0.4382 | 0.4020 / 0.4020 | +0.0362 | +0.0362 |
| num_turns | 9 / 9 | 9 / 9 | 0 | 0 |
| duration_ms | 78873 / 78873 | 95496 / 95496 | -16623 | -16623 |
| input_tokens | 16 / 16 | 18 / 18 | -2 | -2 |
| output_tokens | 6045 / 6045 | 7994 / 7994 | -1949 | -1949 |
| cache_creation_input_tokens | 33062 / 33062 | 21577 / 21577 | +11485 | +11485 |
| cache_read_input_tokens | 263549 / 263549 | 347013 / 347013 | -83464 | -83464 |
| tool_errors | 3 / 3 | 2 / 2 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
