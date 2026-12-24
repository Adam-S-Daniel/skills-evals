# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T112850Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T112256Z-d47b9b; started 2026-12-24T11:28:50Z, ended 2026-12-24T11:32:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.55, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.83 over 2 call(s); agent $0.83, judge $0.00, guard $0.00; last agent call $0.42
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.80 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 5 of 7) | 0.4114 / 0.4114 |
| without_skill | 1 | 0 | 5/7 | skipped: the version with the skill passed more checks (7 of 7 vs 5 of 7) | 0.4207 / 0.4207 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4114 / 0.4114 | 0.4207 / 0.4207 | -0.0093 | -0.0093 |
| num_turns | 7 / 7 | 8 / 8 | -1 | -1 |
| duration_ms | 86954 / 86954 | 119339 / 119339 | -32385 | -32385 |
| input_tokens | 14 / 14 | 18 / 18 | -4 | -4 |
| output_tokens | 4344 / 4344 | 6082 / 6082 | -1738 | -1738 |
| cache_creation_input_tokens | 34042 / 34042 | 28266 / 28266 | +5776 | +5776 |
| cache_read_input_tokens | 183384 / 183384 | 284973 / 284973 | -101589 | -101589 |
| tool_errors | 1 / 1 | 7 / 7 | -6 | -6 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 0/1 |
| signing-on-runner | 1/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
