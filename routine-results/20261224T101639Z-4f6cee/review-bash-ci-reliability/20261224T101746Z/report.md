# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T101746Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T101639Z-4f6cee; started 2026-12-24T10:17:46Z, ended 2026-12-24T10:21:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.81 over 2 call(s); agent $0.81, judge $0.00, guard $0.00; last agent call $0.40
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.80 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 5 of 7) | 0.4121 / 0.4121 |
| without_skill | 1 | 0 | 5/7 | skipped: the version with the skill passed more checks (7 of 7 vs 5 of 7) | 0.4029 / 0.4029 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4121 / 0.4121 | 0.4029 / 0.4029 | +0.0092 | +0.0092 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 50522 / 50522 | 132827 / 132827 | -82305 | -82305 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 5830 / 5830 | 5983 / 5983 | -153 | -153 |
| cache_creation_input_tokens | 33465 / 33465 | 27974 / 27974 | +5491 | +5491 |
| cache_read_input_tokens | 138760 / 138760 | 199799 / 199799 | -61039 | -61039 |
| tool_errors | 2 / 2 | 6 / 6 | -4 | -4 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 0/1 |
| signing-on-runner | 1/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
