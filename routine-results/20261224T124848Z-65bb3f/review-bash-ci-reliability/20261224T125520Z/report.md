# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T125520Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124848Z-65bb3f; started 2026-12-24T12:55:20Z, ended 2026-12-24T12:58:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.31 over 4 call(s); agent $1.08, judge $0.24, guard $0.00; last agent call $0.48
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.11); Fable meter 0.03 points; 4 role total(s) without token counts priced from $1.08 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6, claude-sonnet-5-6; without_skill=claude-opus-5-6, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.6 (8.6 to 8.6, 1 judged) | 0.5923 / 0.5923 |
| without_skill | 1 | 0 | 6/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.4830 / 0.4830 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5923 / 0.5923 | 0.4830 / 0.4830 | +0.1092 | +0.1092 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 72071 / 72071 | 71615 / 71615 | +456 | +456 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 5078 / 5078 | 5001 / 5001 | +77 | +77 |
| cache_creation_input_tokens | 34787 / 34787 | 22013 / 22013 | +12774 | +12774 |
| cache_read_input_tokens | 230299 / 230299 | 185796 / 185796 | +44503 | +44503 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
