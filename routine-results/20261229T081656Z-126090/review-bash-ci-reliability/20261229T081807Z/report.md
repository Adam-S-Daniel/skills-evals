# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T081807Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T081656Z-126090; started 2026-12-29T08:18:07Z, ended 2026-12-29T08:21:49Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.03 over 2 call(s); agent $1.03, judge $0.00, guard $0.00; last agent call $0.63
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.08 to 0.09); Fable meter 0.00 points; 2 role total(s) without token counts priced from $1.00 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.3967 / 0.3967 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.6299 / 0.6299 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3967 / 0.3967 | 0.6299 / 0.6299 | -0.2332 | -0.2332 |
| num_turns | 7 / 7 | 18 / 18 | -11 | -11 |
| duration_ms | 72993 / 72993 | 141161 / 141161 | -68168 | -68168 |
| input_tokens | 14 / 14 | 28 / 28 | -14 | -14 |
| output_tokens | 4544 / 4544 | 9102 / 9102 | -4558 | -4558 |
| cache_creation_input_tokens | 32215 / 32215 | 40718 / 40718 | -8503 | -8503 |
| cache_read_input_tokens | 183954 / 183954 | 557958 / 557958 | -374004 | -374004 |
| tool_errors | 1 / 1 | 6 / 6 | -5 | -5 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 1/1 |
| signing-on-runner | 1/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
