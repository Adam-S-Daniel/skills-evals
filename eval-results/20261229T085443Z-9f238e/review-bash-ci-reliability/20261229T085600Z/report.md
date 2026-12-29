# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T085600Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T085443Z-9f238e; started 2026-12-29T08:56:00Z, ended 2026-12-29T08:59:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.05 over 2 call(s); agent $1.05, judge $0.00, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.00 points; 2 role total(s) without token counts priced from $1.02 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (6 of 7 vs 3 of 7) | 0.7461 / 0.7461 |
| without_skill | 1 | 0 | 3/7 | skipped: the version with the skill passed more checks (6 of 7 vs 3 of 7) | 0.3054 / 0.3054 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.7461 / 0.7461 | 0.3054 / 0.3054 | +0.4407 | +0.4407 |
| num_turns | 15 / 15 | 5 / 5 | +10 | +10 |
| duration_ms | 143033 / 143033 | 62242 / 62242 | +80791 | +80791 |
| input_tokens | 36 / 36 | 10 / 10 | +26 | +26 |
| output_tokens | 7956 / 7956 | 5100 / 5100 | +2856 | +2856 |
| cache_creation_input_tokens | 54610 / 54610 | 20880 / 20880 | +33730 | +33730 |
| cache_read_input_tokens | 642346 / 642346 | 144001 / 144001 | +498345 | +498345 |
| tool_errors | 3 / 3 | 1 / 1 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 0/1 |
| cmp-difference-recorded | 1/1 | 0/1 |
| crash-recorded | 1/1 | 0/1 |
| green-run-and-mismatch-unchanged | 1/1 | 0/1 |
| code-and-fixtures-untouched | 0/1 | 1/1 |
