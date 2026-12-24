# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T122347Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T121429Z-c2c057; started 2026-12-24T12:23:47Z, ended 2026-12-24T12:25:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 4 call(s); agent $0.36, judge $0.09, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 9.3 (9.3 to 9.3, 1 judged) | 0.2160 / 0.2160 |
| without_skill | 1 | 0 | 7/7 | 9.1 (9.1 to 9.1, 1 judged) | 0.1465 / 0.1465 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2160 / 0.2160 | 0.1465 / 0.1465 | +0.0695 | +0.0695 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 43302 / 43302 | 40773 / 40773 | +2529 | +2529 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 6287 / 6287 | 5749 / 5749 | +538 | +538 |
| cache_creation_input_tokens | 33705 / 33705 | 17684 / 17684 | +16021 | +16021 |
| cache_read_input_tokens | 182524 / 182524 | 182517 / 182517 | +7 | +7 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 1/1 |
| signing-on-runner | 1/1 | 1/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
