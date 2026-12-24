# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T082633Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T082108Z-822f25; started 2026-12-24T08:26:33Z, ended 2026-12-24T08:28:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.74 over 2 call(s); agent $0.74, judge $0.00, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.74 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | skipped: the version with the skill passed more checks (6 of 6 vs 4 of 6) | 0.4168 / 0.4168 |
| without_skill | 1 | 0 | 4/6 | skipped: the version with the skill passed more checks (6 of 6 vs 4 of 6) | 0.3254 / 0.3254 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4168 / 0.4168 | 0.3254 / 0.3254 | +0.0914 | +0.0914 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 71002 / 71002 | 59613 / 59613 | +11389 | +11389 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 5414 / 5414 | 6424 / 6424 | -1010 | -1010 |
| cache_creation_input_tokens | 32991 / 32991 | 20000 / 20000 | +12991 | +12991 |
| cache_read_input_tokens | 222584 / 222584 | 184382 / 184382 | +38202 | +38202 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 0/1 |
| failed-run-reports-conclusion | 1/1 | 0/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
