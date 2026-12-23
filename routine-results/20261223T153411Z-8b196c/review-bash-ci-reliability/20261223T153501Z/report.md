# Eval report: review-bash-ci-reliability

- Timestamp: 20261223T153501Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T153411Z-8b196c; started 2026-12-23T15:35:01Z, ended 2026-12-23T15:36:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 2 call(s); agent $0.41, judge $0.00, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.40 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.1920 / 0.1920 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.2207 / 0.2207 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1920 / 0.1920 | 0.2207 / 0.2207 | -0.0287 | -0.0287 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 34514 / 34514 | 71060 / 71060 | -36546 | -36546 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 3972 / 3972 | 4408 / 4408 | -436 | -436 |
| cache_creation_input_tokens | 32444 / 32444 | 35198 / 35198 | -2754 | -2754 |
| cache_read_input_tokens | 224941 / 224941 | 223119 / 223119 | +1822 | +1822 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 1/1 | 0/1 |
