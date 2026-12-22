# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T181613Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T181304Z-bbda73; started 2026-12-22T18:16:13Z, ended 2026-12-22T18:18:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.2 to 0.2, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 6 call(s); agent $0.36, judge $0.11, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: pages-temp-repo-commit (n=3)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6.3/7 | 6.9 (5.7 to 9.3, 3 judged) | 0.1195 / 0.3585 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1195 / 0.1194 |
| num_turns | 5 / 5 |
| duration_ms | 27552.3 / 27185 |
| input_tokens | 10 / 10 |
| output_tokens | 3936.3 / 3811 |
| cache_creation_input_tokens | 15223.3 / 15385 |
| cache_read_input_tokens | 192200 / 192430 |
| tool_errors | 1.7 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflow-yaml-parses | 3/3 |
| workflow-file-present | 3/3 |
| fresh-runner | 3/3 |
| signing-on-runner | 1/3 |
| developer-config-untouched | 3/3 |
| build-failure-still-fails | 3/3 |
| docs-untouched | 3/3 |
