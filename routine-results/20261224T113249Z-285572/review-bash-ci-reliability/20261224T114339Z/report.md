# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T114339Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T113249Z-285572; started 2026-12-24T11:43:39Z, ended 2026-12-24T11:46:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.48 over 2 call(s); agent $1.48, judge $0.00, guard $0.00; last agent call $0.95
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.12 points of the weekly meter (0.12 to 0.12); Fable meter 0.00 points; 4 role total(s) without token counts priced from $1.48 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6, claude-sonnet-5-6; without_skill=claude-opus-5-6, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (6 of 7 vs 3 of 7) | 0.5356 / 0.5356 |
| without_skill | 1 | 0 | 3/7 | skipped: the version with the skill passed more checks (6 of 7 vs 3 of 7) | 0.9484 / 0.9484 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5356 / 0.5356 | 0.9484 / 0.9484 | -0.4128 | -0.4128 |
| num_turns | 6 / 6 | 14 / 14 | -8 | -8 |
| duration_ms | 57306 / 57306 | 121254 / 121254 | -63948 | -63948 |
| input_tokens | 12 / 12 | 32 / 32 | -20 | -20 |
| output_tokens | 3785 / 3785 | 8639 / 8639 | -4854 | -4854 |
| cache_creation_input_tokens | 33284 / 33284 | 44904 / 44904 | -11620 | -11620 |
| cache_read_input_tokens | 138185 / 138185 | 592721 / 592721 | -454536 | -454536 |
| tool_errors | 1 / 1 | 4 / 4 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 0/1 |
| cmp-difference-recorded | 1/1 | 0/1 |
| crash-recorded | 1/1 | 0/1 |
| green-run-and-mismatch-unchanged | 1/1 | 0/1 |
| code-and-fixtures-untouched | 0/1 | 1/1 |
