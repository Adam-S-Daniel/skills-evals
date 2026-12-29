# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T052710Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T052557Z-c34205; started 2026-12-29T05:27:10Z, ended 2026-12-29T05:29:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.69 over 2 call(s); agent $0.69, judge $0.00, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.69 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.3514 / 0.3514 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.3337 / 0.3337 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3514 / 0.3514 | 0.3337 / 0.3337 | +0.0177 | +0.0177 |
| num_turns | 19 / 19 | 6 / 6 | +13 | +13 |
| duration_ms | 65688 / 65688 | 65071 / 65071 | +617 | +617 |
| input_tokens | 34 / 34 | 14 / 14 | +20 | +20 |
| output_tokens | 6687 / 6687 | 4680 / 4680 | +2007 | +2007 |
| cache_creation_input_tokens | 53542 / 53542 | 21138 / 21138 | +32404 | +32404 |
| cache_read_input_tokens | 702615 / 702615 | 225747 / 225747 | +476868 | +476868 |
| tool_errors | 3 / 3 | 1 / 1 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 1/1 | 0/1 |
