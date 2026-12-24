# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T113537Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T112256Z-d47b9b; started 2026-12-24T11:35:37Z, ended 2026-12-24T11:38:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.55, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.58 over 2 call(s); agent $0.58, judge $0.00, guard $0.00; last agent call $0.34
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.56 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.2336 / 0.2336 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.3415 / 0.3415 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2336 / 0.2336 | 0.3415 / 0.3415 | -0.1079 | -0.1079 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 110827 / 110827 | 70639 / 70639 | +40188 | +40188 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 5312 / 5312 | 5528 / 5528 | -216 | -216 |
| cache_creation_input_tokens | 34777 / 34777 | 21879 / 21879 | +12898 | +12898 |
| cache_read_input_tokens | 226673 / 226673 | 229204 / 229204 | -2531 | -2531 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 1/1 |
| signing-on-runner | 1/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
