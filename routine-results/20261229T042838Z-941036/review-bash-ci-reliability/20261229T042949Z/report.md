# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T042949Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T042838Z-941036; started 2026-12-29T04:29:49Z, ended 2026-12-29T04:35:02Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.61 over 4 call(s); agent $0.52, judge $0.10, guard $0.00; last agent call $0.27
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.07); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.58 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 9.3 (9.3 to 9.3, 1 judged) | 0.2440 / 0.2440 |
| without_skill | 1 | 0 | 7/7 | 8.6 (8.6 to 8.6, 1 judged) | 0.2732 / 0.2732 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2440 / 0.2440 | 0.2732 / 0.2732 | -0.0293 | -0.0293 |
| num_turns | 8 / 8 | 11 / 11 | -3 | -3 |
| duration_ms | 124391 / 124391 | 165230 / 165230 | -40839 | -40839 |
| input_tokens | 16 / 16 | 28 / 28 | -12 | -12 |
| output_tokens | 5972 / 5972 | 8813 / 8813 | -2841 | -2841 |
| cache_creation_input_tokens | 36718 / 36718 | 28649 / 28649 | +8069 | +8069 |
| cache_read_input_tokens | 229302 / 229302 | 482414 / 482414 | -253112 | -253112 |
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
