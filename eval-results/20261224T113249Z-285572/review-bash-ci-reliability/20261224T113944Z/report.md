# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T113944Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T113249Z-285572; started 2026-12-24T11:39:44Z, ended 2026-12-24T11:42:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.55, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.71 over 2 call(s); agent $0.71, judge $0.00, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.69 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (6 of 7 vs 3 of 7) | 0.3992 / 0.3992 |
| without_skill | 1 | 0 | 3/7 | skipped: the version with the skill passed more checks (6 of 7 vs 3 of 7) | 0.3140 / 0.3140 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3992 / 0.3992 | 0.3140 / 0.3140 | +0.0853 | +0.0853 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 65836 / 65836 | 64800 / 64800 | +1036 | +1036 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 4894 / 4894 | 4887 / 4887 | +7 | +7 |
| cache_creation_input_tokens | 32632 / 32632 | 21294 / 21294 | +11338 | +11338 |
| cache_read_input_tokens | 138674 / 138674 | 184972 / 184972 | -46298 | -46298 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 0/1 |
| cmp-difference-recorded | 1/1 | 0/1 |
| crash-recorded | 1/1 | 0/1 |
| green-run-and-mismatch-unchanged | 1/1 | 0/1 |
| code-and-fixtures-untouched | 0/1 | 1/1 |
