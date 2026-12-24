# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T084709Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T084256Z-368c42; started 2026-12-24T08:47:09Z, ended 2026-12-24T08:50:23Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.83 over 4 call(s); agent $0.73, judge $0.10, guard $0.00; last agent call $0.34
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.81 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.3 (8.3 to 8.3, 1 judged) | 0.3960 / 0.3960 |
| without_skill | 1 | 0 | 6/7 | 9.1 (9.1 to 9.1, 1 judged) | 0.3373 / 0.3373 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3960 / 0.3960 | 0.3373 / 0.3373 | +0.0587 | +0.0587 |
| num_turns | 16 / 16 | 6 / 6 | +10 | +10 |
| duration_ms | 121762 / 121762 | 48961 / 48961 | +72801 | +72801 |
| input_tokens | 34 / 34 | 14 / 14 | +20 | +20 |
| output_tokens | 9560 / 9560 | 4807 / 4807 | +4753 | +4753 |
| cache_creation_input_tokens | 54470 / 54470 | 20463 / 20463 | +34007 | +34007 |
| cache_read_input_tokens | 589359 / 589359 | 223957 / 223957 | +365402 | +365402 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
