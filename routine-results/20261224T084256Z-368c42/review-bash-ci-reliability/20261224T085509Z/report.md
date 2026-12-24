# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T085509Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T084256Z-368c42; started 2026-12-24T08:55:09Z, ended 2026-12-24T08:59:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.83 over 4 call(s); agent $1.59, judge $0.24, guard $0.00; last agent call $0.70
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.15 points of the weekly meter (0.14 to 0.16); Fable meter 0.03 points; 3 role total(s) without token counts priced from $1.57 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.8945 / 0.8945 |
| without_skill | 1 | 0 | 6/7 | 8.1 (8.1 to 8.1, 1 judged) | 0.6970 / 0.6970 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.8945 / 0.8945 | 0.6970 / 0.6970 | +0.1975 | +0.1975 |
| num_turns | 14 / 14 | 15 / 15 | -1 | -1 |
| duration_ms | 98346 / 98346 | 122493 / 122493 | -24147 | -24147 |
| input_tokens | 28 / 28 | 34 / 34 | -6 | -6 |
| output_tokens | 8521 / 8521 | 9113 / 9113 | -592 | -592 |
| cache_creation_input_tokens | 55258 / 55258 | 46231 / 46231 | +9027 | +9027 |
| cache_read_input_tokens | 492158 / 492158 | 620387 / 620387 | -128229 | -128229 |
| tool_errors | 4 / 4 | 3 / 3 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
