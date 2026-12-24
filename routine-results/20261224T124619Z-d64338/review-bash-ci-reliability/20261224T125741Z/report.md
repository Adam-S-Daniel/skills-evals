# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T125741Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124619Z-d64338; started 2026-12-24T12:57:41Z, ended 2026-12-24T13:00:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.18 over 4 call(s); agent $0.99, judge $0.19, guard $0.00; last agent call $0.59
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.98 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 9.0 (9.0 to 9.0, 1 judged) | 0.4019 / 0.4019 |
| without_skill | 1 | 0 | 7/7 | 8.3 (8.3 to 8.3, 1 judged) | 0.5897 / 0.5897 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4019 / 0.4019 | 0.5897 / 0.5897 | -0.1879 | -0.1879 |
| num_turns | 7 / 7 | 15 / 15 | -8 | -8 |
| duration_ms | 73099 / 73099 | 89614 / 89614 | -16515 | -16515 |
| input_tokens | 14 / 14 | 22 / 22 | -8 | -8 |
| output_tokens | 4579 / 4579 | 9990 / 9990 | -5411 | -5411 |
| cache_creation_input_tokens | 32849 / 32849 | 37189 / 37189 | -4340 | -4340 |
| cache_read_input_tokens | 185062 / 185062 | 461705 / 461705 | -276643 | -276643 |
| tool_errors | 1 / 1 | 5 / 5 | -4 | -4 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 1/1 |
| signing-on-runner | 1/1 | 1/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
