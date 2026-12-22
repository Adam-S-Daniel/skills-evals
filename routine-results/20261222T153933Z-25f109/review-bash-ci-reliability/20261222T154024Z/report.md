# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T154024Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261222T153933Z-25f109; started 2026-12-22T15:40:24Z, ended 2026-12-22T15:42:49Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.17 to 0.17, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.78 over 2 call(s); agent $0.78, judge $0.00, guard $0.00; last agent call $0.34
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.77 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.4416 / 0.4416 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.3359 / 0.3359 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4416 / 0.4416 | 0.3359 / 0.3359 | +0.1056 | +0.1056 |
| num_turns | 8 / 8 | 4 / 4 | +4 | +4 |
| duration_ms | 87764 / 87764 | 45780 / 45780 | +41984 | +41984 |
| input_tokens | 16 / 16 | 8 / 8 | +8 | +8 |
| output_tokens | 5843 / 5843 | 4186 / 4186 | +1657 | +1657 |
| cache_creation_input_tokens | 33531 / 33531 | 28232 / 28232 | +5299 | +5299 |
| cache_read_input_tokens | 229357 / 229357 | 131621 / 131621 | +97736 | +97736 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 1/1 |
| signing-on-runner | 1/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
