# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T124954Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124619Z-d64338; started 2026-12-24T12:49:54Z, ended 2026-12-24T12:52:50Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 2 call(s); agent $0.41, judge $0.00, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.2195 / 0.2195 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.1895 / 0.1895 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2195 / 0.2195 | 0.1895 / 0.1895 | +0.0300 | +0.0300 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 85288 / 85288 | 80805 / 80805 | +4483 | +4483 |
| input_tokens | 16 / 16 | 16 / 16 | 0 | 0 |
| output_tokens | 4950 / 4950 | 6725 / 6725 | -1775 | -1775 |
| cache_creation_input_tokens | 33285 / 33285 | 21794 / 21794 | +11491 | +11491 |
| cache_read_input_tokens | 225920 / 225920 | 273308 / 273308 | -47388 | -47388 |
| tool_errors | 0 / 0 | 4 / 4 | -4 | -4 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 1/1 |
| signing-on-runner | 1/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
