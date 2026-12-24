# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T085923Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T084256Z-368c42; started 2026-12-24T08:59:23Z, ended 2026-12-24T09:02:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.49 over 4 call(s); agent $0.39, judge $0.10, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 9.1 (9.1 to 9.1, 1 judged) | 0.2221 / 0.2221 |
| without_skill | 1 | 0 | 6/7 | 8.8 (8.8 to 8.8, 1 judged) | 0.1678 / 0.1678 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2221 / 0.2221 | 0.1678 / 0.1678 | +0.0543 | +0.0543 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 70863 / 70863 | 83680 / 83680 | -12817 | -12817 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 5496 / 5496 | 4620 / 4620 | +876 | +876 |
| cache_creation_input_tokens | 34391 / 34391 | 20995 / 20995 | +13396 | +13396 |
| cache_read_input_tokens | 181593 / 181593 | 223848 / 223848 | -42255 | -42255 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
