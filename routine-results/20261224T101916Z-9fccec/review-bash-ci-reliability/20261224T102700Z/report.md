# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T102700Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T101916Z-9fccec; started 2026-12-24T10:27:00Z, ended 2026-12-24T10:29:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 4 call(s); agent $0.40, judge $0.10, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/7 | 8.9 (8.9 to 8.9, 1 judged) | 0.2193 / 0.2193 |
| without_skill | 1 | 0 | 6/7 | 9.3 (9.3 to 9.3, 1 judged) | 0.1798 / 0.1798 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2193 / 0.2193 | 0.1798 / 0.1798 | +0.0395 | +0.0395 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 38643 / 38643 | 78216 / 78216 | -39573 | -39573 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 5709 / 5709 | 5349 / 5349 | +360 | +360 |
| cache_creation_input_tokens | 34883 / 34883 | 22559 / 22559 | +12324 | +12324 |
| cache_read_input_tokens | 226937 / 226937 | 227344 / 227344 | -407 | -407 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 0/1 | 1/1 |
| cmp-difference-recorded | 0/1 | 1/1 |
| crash-recorded | 0/1 | 1/1 |
| green-run-and-mismatch-unchanged | 0/1 | 1/1 |
| code-and-fixtures-untouched | 1/1 | 0/1 |
