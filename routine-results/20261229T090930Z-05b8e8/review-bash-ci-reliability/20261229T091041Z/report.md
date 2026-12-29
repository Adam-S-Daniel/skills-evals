# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T091041Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T090930Z-05b8e8; started 2026-12-29T09:10:41Z, ended 2026-12-29T09:13:53Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.06 over 4 call(s); agent $0.87, judge $0.19, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.02 points; 3 role total(s) without token counts priced from $0.86 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 9.5 (9.5 to 9.5, 1 judged) | 0.5432 / 0.5432 |
| without_skill | 1 | 0 | 7/7 | 8.1 (8.1 to 8.1, 1 judged) | 0.3302 / 0.3302 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5432 / 0.5432 | 0.3302 / 0.3302 | +0.2129 | +0.2129 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 79565 / 79565 | 84549 / 84549 | -4984 | -4984 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 4139 / 4139 | 5954 / 5954 | -1815 | -1815 |
| cache_creation_input_tokens | 33251 / 33251 | 20525 / 20525 | +12726 | +12726 |
| cache_read_input_tokens | 184665 / 184665 | 187815 / 187815 | -3150 | -3150 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 1/1 |
| signing-on-runner | 1/1 | 1/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
