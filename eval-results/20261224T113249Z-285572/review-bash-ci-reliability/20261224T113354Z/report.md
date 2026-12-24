# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T113354Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T113249Z-285572; started 2026-12-24T11:33:54Z, ended 2026-12-24T11:38:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.55, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.71 over 4 call(s); agent $1.46, judge $0.25, guard $0.00; last agent call $1.01
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.14 points of the weekly meter (0.13 to 0.15); Fable meter 0.03 points; 3 role total(s) without token counts priced from $1.45 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-opus-5-6, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.1 (8.1 to 8.1, 1 judged) | 0.4514 / 0.4514 |
| without_skill | 1 | 0 | 6/7 | 8.4 (8.4 to 8.4, 1 judged) | 1.0087 / 1.0087 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4514 / 0.4514 | 1.0087 / 1.0087 | -0.5573 | -0.5573 |
| num_turns | 7 / 7 | 14 / 14 | -7 | -7 |
| duration_ms | 81539 / 81539 | 143676 / 143676 | -62137 | -62137 |
| input_tokens | 14 / 14 | 34 / 34 | -20 | -20 |
| output_tokens | 6179 / 6179 | 7612 / 7612 | -1433 | -1433 |
| cache_creation_input_tokens | 34845 / 34845 | 43694 / 43694 | -8849 | -8849 |
| cache_read_input_tokens | 184159 / 184159 | 625905 / 625905 | -441746 | -441746 |
| tool_errors | 1 / 1 | 4 / 4 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
