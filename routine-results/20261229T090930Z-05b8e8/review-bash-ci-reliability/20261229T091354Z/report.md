# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T091354Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T090930Z-05b8e8; started 2026-12-29T09:13:54Z, ended 2026-12-29T09:17:58Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.1, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.51 over 2 call(s); agent $0.51, judge $0.00, guard $0.00; last agent call $0.27
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 5 of 7) | 0.2360 / 0.2360 |
| without_skill | 1 | 0 | 5/7 | skipped: the version with the skill passed more checks (7 of 7 vs 5 of 7) | 0.2692 / 0.2692 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2360 / 0.2360 | 0.2692 / 0.2692 | -0.0332 | -0.0332 |
| num_turns | 7 / 7 | 10 / 10 | -3 | -3 |
| duration_ms | 100062 / 100062 | 133299 / 133299 | -33237 | -33237 |
| input_tokens | 14 / 14 | 22 / 22 | -8 | -8 |
| output_tokens | 5825 / 5825 | 8502 / 8502 | -2677 | -2677 |
| cache_creation_input_tokens | 35994 / 35994 | 32115 / 32115 | +3879 | +3879 |
| cache_read_input_tokens | 184593 / 184593 | 403908 / 403908 | -219315 | -219315 |
| tool_errors | 1 / 1 | 3 / 3 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 0/1 |
| signing-on-runner | 1/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
