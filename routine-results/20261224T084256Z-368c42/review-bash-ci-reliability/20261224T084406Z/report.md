# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T084406Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T084256Z-368c42; started 2026-12-24T08:44:06Z, ended 2026-12-24T08:47:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.49, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.99 over 4 call(s); agent $0.75, judge $0.24, guard $0.00; last agent call $0.34
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.72 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.4087 / 0.4087 |
| without_skill | 1 | 0 | 6/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.3407 / 0.3407 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4087 / 0.4087 | 0.3407 / 0.3407 | +0.0680 | +0.0680 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 67618 / 67618 | 81201 / 81201 | -13583 | -13583 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 4710 / 4710 | 5383 / 5383 | -673 | -673 |
| cache_creation_input_tokens | 34145 / 34145 | 22012 / 22012 | +12133 | +12133 |
| cache_read_input_tokens | 138855 / 138855 | 222848 / 222848 | -83993 | -83993 |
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
