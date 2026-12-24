# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T102707Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T101639Z-4f6cee; started 2026-12-24T10:27:07Z, ended 2026-12-24T10:30:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.56 over 4 call(s); agent $0.46, judge $0.10, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.54 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 5.4 (5.4 to 5.4, 1 judged) | 0.2754 / 0.2754 |
| without_skill | 1 | 0 | 6/7 | 5.0 (5.0 to 5.0, 1 judged) | 0.1822 / 0.1822 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2754 / 0.2754 | 0.1822 / 0.1822 | +0.0932 | +0.0932 |
| num_turns | 19 / 19 | 6 / 6 | +13 | +13 |
| duration_ms | 80293 / 80293 | 86661 / 86661 | -6368 | -6368 |
| input_tokens | 20 / 20 | 14 / 14 | +6 | +6 |
| output_tokens | 8785 / 8785 | 5805 / 5805 | +2980 | +2980 |
| cache_creation_input_tokens | 37408 / 37408 | 21908 / 21908 | +15500 | +15500 |
| cache_read_input_tokens | 378796 / 378796 | 228625 / 228625 | +150171 | +150171 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 1/1 |
| signing-on-runner | 0/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
