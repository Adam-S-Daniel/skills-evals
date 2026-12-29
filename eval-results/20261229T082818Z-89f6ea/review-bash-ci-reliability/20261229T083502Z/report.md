# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T083502Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T082818Z-89f6ea; started 2026-12-29T08:35:02Z, ended 2026-12-29T08:38:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 2 call(s); agent $0.60, judge $0.00, guard $0.00; last agent call $0.39
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.57 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.2055 / 0.2055 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.3936 / 0.3936 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2055 / 0.2055 | 0.3936 / 0.3936 | -0.1881 | -0.1881 |
| num_turns | 8 / 8 | 18 / 18 | -10 | -10 |
| duration_ms | 49068 / 49068 | 168725 / 168725 | -119657 | -119657 |
| input_tokens | 16 / 16 | 44 / 44 | -28 | -28 |
| output_tokens | 4401 / 4401 | 10221 / 10221 | -5820 | -5820 |
| cache_creation_input_tokens | 32903 / 32903 | 44572 / 44572 | -11669 | -11669 |
| cache_read_input_tokens | 224914 / 224914 | 881592 / 881592 | -656678 | -656678 |
| tool_errors | 0 / 0 | 3 / 3 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 1/1 | 0/1 |
