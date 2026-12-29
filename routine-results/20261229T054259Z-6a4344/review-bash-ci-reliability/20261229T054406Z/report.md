# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T054406Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T054259Z-6a4344; started 2026-12-29T05:44:06Z, ended 2026-12-29T05:45:41Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 2 call(s); agent $0.37, judge $0.00, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.37 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.2184 / 0.2184 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.1511 / 0.1511 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2184 / 0.2184 | 0.1511 / 0.1511 | +0.0673 | +0.0673 |
| num_turns | 9 / 9 | 6 / 6 | +3 | +3 |
| duration_ms | 42287 / 42287 | 43321 / 43321 | -1034 | -1034 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 5986 / 5986 | 5477 / 5477 | +509 | +509 |
| cache_creation_input_tokens | 32791 / 32791 | 18402 / 18402 | +14389 | +14389 |
| cache_read_input_tokens | 273544 / 273544 | 226661 / 226661 | +46883 | +46883 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 1/1 |
| signing-on-runner | 1/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
