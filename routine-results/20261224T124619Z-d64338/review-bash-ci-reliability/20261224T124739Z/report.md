# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T124739Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124619Z-d64338; started 2026-12-24T12:47:39Z, ended 2026-12-24T12:49:53Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.83 over 4 call(s); agent $0.65, judge $0.18, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.64 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.7 (8.7 to 8.7, 1 judged) | 0.3225 / 0.3225 |
| without_skill | 1 | 0 | 7/7 | 8.3 (8.3 to 8.3, 1 judged) | 0.3286 / 0.3286 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3225 / 0.3225 | 0.3286 / 0.3286 | -0.0061 | -0.0061 |
| num_turns | 5 / 5 | 6 / 6 | -1 | -1 |
| duration_ms | 28516 / 28516 | 81200 / 81200 | -52684 | -52684 |
| input_tokens | 8 / 8 | 14 / 14 | -6 | -6 |
| output_tokens | 3364 / 3364 | 5534 / 5534 | -2170 | -2170 |
| cache_creation_input_tokens | 29565 / 29565 | 20135 / 20135 | +9430 | +9430 |
| cache_read_input_tokens | 93349 / 93349 | 233512 / 233512 | -140163 | -140163 |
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
