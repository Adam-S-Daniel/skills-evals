# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T102923Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T101916Z-9fccec; started 2026-12-24T10:29:23Z, ended 2026-12-24T10:31:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 2 call(s); agent $0.39, judge $0.00, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.36 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.2035 / 0.2035 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.1822 / 0.1822 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2035 / 0.2035 | 0.1822 / 0.1822 | +0.0213 | +0.0213 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 42624 / 42624 | 88965 / 88965 | -46341 | -46341 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 4495 / 4495 | 5232 / 5232 | -737 | -737 |
| cache_creation_input_tokens | 32264 / 32264 | 22611 / 22611 | +9653 | +9653 |
| cache_read_input_tokens | 222682 / 222682 | 228328 / 228328 | -5646 | -5646 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 1/1 | 0/1 |
