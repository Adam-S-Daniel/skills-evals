# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T082209Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T082108Z-822f25; started 2026-12-24T08:22:09Z, ended 2026-12-24T08:25:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.98 over 4 call(s); agent $0.73, judge $0.26, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.73 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.3998 / 0.3998 |
| without_skill | 1 | 0 | 6/6 | 7.0 (7.0 to 7.0, 1 judged) | 0.3258 / 0.3258 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3998 / 0.3998 | 0.3258 / 0.3258 | +0.0740 | +0.0740 |
| num_turns | 7 / 7 | 8 / 8 | -1 | -1 |
| duration_ms | 65138 / 65138 | 70546 / 70546 | -5408 | -5408 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 5690 / 5690 | 6074 / 6074 | -384 | -384 |
| cache_creation_input_tokens | 31307 / 31307 | 18895 / 18895 | +12412 | +12412 |
| cache_read_input_tokens | 177375 / 177375 | 265638 / 265638 | -88263 | -88263 |
| tool_errors | 4 / 4 | 2 / 2 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
