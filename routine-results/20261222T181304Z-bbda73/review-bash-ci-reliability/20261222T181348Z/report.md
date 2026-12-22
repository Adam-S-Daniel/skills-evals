# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T181348Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T181304Z-bbda73; started 2026-12-22T18:13:48Z, ended 2026-12-22T18:16:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.2 to 0.2, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.15 over 6 call(s); agent $0.87, judge $0.28, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.09); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.87 at the legacy rate

## Fixture: pages-temp-repo-commit (n=3)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6/7 | 5.4 (5.2 to 5.9, 3 judged) | 0.2902 / 0.8706 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2902 / 0.2154 |
| num_turns | 5 / 5 |
| duration_ms | 35284.3 / 33558 |
| input_tokens | 10 / 10 |
| output_tokens | 3002 / 3051 |
| cache_creation_input_tokens | 24257.7 / 14543 |
| cache_read_input_tokens | 180372.7 / 189595 |
| tool_errors | 1 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflow-yaml-parses | 3/3 |
| workflow-file-present | 3/3 |
| fresh-runner | 3/3 |
| signing-on-runner | 0/3 |
| developer-config-untouched | 3/3 |
| build-failure-still-fails | 3/3 |
| docs-untouched | 3/3 |
