# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T085930Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T084516Z-a25bc6; started 2026-12-24T08:59:30Z, ended 2026-12-24T09:02:36Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 2 call(s); agent $0.41, judge $0.00, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.38 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.2206 / 0.2206 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.1872 / 0.1872 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2206 / 0.2206 | 0.1872 / 0.1872 | +0.0334 | +0.0334 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 66253 / 66253 | 107255 / 107255 | -41002 | -41002 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 5866 / 5866 | 6003 / 6003 | -137 | -137 |
| cache_creation_input_tokens | 32996 / 32996 | 21969 / 21969 | +11027 | +11027 |
| cache_read_input_tokens | 228026 / 228026 | 228598 / 228598 | -572 | -572 |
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
