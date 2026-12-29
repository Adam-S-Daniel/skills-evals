# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T071742Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T071632Z-8c7882; started 2026-12-29T07:17:42Z, ended 2026-12-29T07:20:45Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.04 over 4 call(s); agent $0.80, judge $0.24, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.80 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.6 (4.6 to 4.6, 1 judged) | 0.4028 / 0.4028 |
| without_skill | 1 | 0 | 6/6 | 7.5 (7.5 to 7.5, 1 judged) | 0.3982 / 0.3982 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4028 / 0.4028 | 0.3982 / 0.3982 | +0.0046 | +0.0046 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 65887 / 65887 | 87497 / 87497 | -21610 | -21610 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 5347 / 5347 | 8164 / 8164 | -2817 | -2817 |
| cache_creation_input_tokens | 32464 / 32464 | 22522 / 22522 | +9942 | +9942 |
| cache_read_input_tokens | 180715 / 180715 | 273674 / 273674 | -92959 | -92959 |
| tool_errors | 3 / 3 | 0 / 0 | +3 | +3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
