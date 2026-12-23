# Eval report: review-bash-ci-reliability

- Timestamp: 20261223T135549Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T135457Z-e7b927; started 2026-12-23T13:55:49Z, ended 2026-12-23T13:58:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.83 over 4 call(s); agent $0.74, judge $0.09, guard $0.00; last agent call $0.32
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.83 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 9.0 (9.0 to 9.0, 1 judged) | 0.4221 / 0.4221 |
| without_skill | 1 | 0 | 7/7 | 8.8 (8.8 to 8.8, 1 judged) | 0.3153 / 0.3153 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4221 / 0.4221 | 0.3153 / 0.3153 | +0.1068 | +0.1068 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 77462 / 77462 | 73114 / 73114 | +4348 | +4348 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 4896 / 4896 | 5212 / 5212 | -316 | -316 |
| cache_creation_input_tokens | 34669 / 34669 | 20513 / 20513 | +14156 | +14156 |
| cache_read_input_tokens | 229198 / 229198 | 227335 / 227335 | +1863 | +1863 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 1/1 |
| signing-on-runner | 1/1 | 1/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
