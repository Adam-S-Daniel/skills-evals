# Eval report: review-bash-ci-reliability

- Timestamp: 20261223T170548Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T170454Z-baf3e0; started 2026-12-23T17:05:48Z, ended 2026-12-23T17:08:26Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 2 call(s); agent $0.60, judge $0.00, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.59 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.4252 / 0.4252 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.1747 / 0.1747 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4252 / 0.4252 | 0.1747 / 0.1747 | +0.2505 | +0.2505 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 70678 / 70678 | 79541 / 79541 | -8863 | -8863 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 5174 / 5174 | 5405 / 5405 | -231 | -231 |
| cache_creation_input_tokens | 35616 / 35616 | 20960 / 20960 | +14656 | +14656 |
| cache_read_input_tokens | 231442 / 231442 | 227756 / 227756 | +3686 | +3686 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 1/1 |
| signing-on-runner | 1/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
