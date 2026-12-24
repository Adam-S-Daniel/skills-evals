# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T130053Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124619Z-d64338; started 2026-12-24T13:00:53Z, ended 2026-12-24T13:05:43Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.59, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.13 over 4 call(s); agent $1.07, judge $0.06, guard $0.00; last agent call $0.59
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.09); Fable meter 0.00 points; 4 role total(s) without token counts priced from $1.13 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/7 | 5.8 (5.8 to 5.8, 1 judged) | 0.4747 / 0.4747 |
| without_skill | 1 | 0 | 5/7 | 4.5 (4.5 to 4.5, 1 judged) | 0.5911 / 0.5911 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4747 / 0.4747 | 0.5911 / 0.5911 | -0.1165 | -0.1165 |
| num_turns | 10 / 10 | 12 / 12 | -2 | -2 |
| duration_ms | 113237 / 113237 | 153336 / 153336 | -40099 | -40099 |
| input_tokens | 20 / 20 | 24 / 24 | -4 | -4 |
| output_tokens | 6894 / 6894 | 9102 / 9102 | -2208 | -2208 |
| cache_creation_input_tokens | 40536 / 40536 | 39869 / 39869 | +667 | +667 |
| cache_read_input_tokens | 290053 / 290053 | 447486 / 447486 | -157433 | -157433 |
| tool_errors | 7 / 7 | 3 / 3 | +4 | +4 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 0/1 | 0/1 |
| signing-on-runner | 0/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
