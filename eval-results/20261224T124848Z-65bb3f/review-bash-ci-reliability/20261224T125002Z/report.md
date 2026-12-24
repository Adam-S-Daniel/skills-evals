# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T125002Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124848Z-65bb3f; started 2026-12-24T12:50:02Z, ended 2026-12-24T12:52:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.09 over 2 call(s); agent $1.09, judge $0.00, guard $0.00; last agent call $0.45
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.09); Fable meter 0.00 points; 4 role total(s) without token counts priced from $1.09 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6, claude-sonnet-5-6; without_skill=claude-opus-5-6, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (6 of 7 vs 3 of 7) | 0.6353 / 0.6353 |
| without_skill | 1 | 0 | 3/7 | skipped: the version with the skill passed more checks (6 of 7 vs 3 of 7) | 0.4539 / 0.4539 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6353 / 0.6353 | 0.4539 / 0.4539 | +0.1815 | +0.1815 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 77529 / 77529 | 60313 / 60313 | +17216 | +17216 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 5596 / 5596 | 5387 / 5387 | +209 | +209 |
| cache_creation_input_tokens | 35324 / 35324 | 21324 / 21324 | +14000 | +14000 |
| cache_read_input_tokens | 184529 / 184529 | 185124 / 185124 | -595 | -595 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 0/1 |
| cmp-difference-recorded | 1/1 | 0/1 |
| crash-recorded | 1/1 | 0/1 |
| green-run-and-mismatch-unchanged | 1/1 | 0/1 |
| code-and-fixtures-untouched | 0/1 | 1/1 |
