# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T065609Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T065459Z-afcfbc; started 2026-12-29T06:56:09Z, ended 2026-12-29T06:59:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 4 call(s); agent $0.39, judge $0.11, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.6 (8.6 to 8.6, 1 judged) | 0.2224 / 0.2224 |
| without_skill | 1 | 0 | 6/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.1686 / 0.1686 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2224 / 0.2224 | 0.1686 / 0.1686 | +0.0539 | +0.0539 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 66397 / 66397 | 78039 / 78039 | -11642 | -11642 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 5148 / 5148 | 4842 / 4842 | +306 | +306 |
| cache_creation_input_tokens | 34169 / 34169 | 20930 / 20930 | +13239 | +13239 |
| cache_read_input_tokens | 223816 / 223816 | 223853 / 223853 | -37 | -37 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
