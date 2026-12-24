# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T102311Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T101639Z-4f6cee; started 2026-12-24T10:23:11Z, ended 2026-12-24T10:27:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.08 over 2 call(s); agent $1.08, judge $0.00, guard $0.00; last agent call $0.41
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.00 points; 2 role total(s) without token counts priced from $1.06 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 5 of 7) | 0.6717 / 0.6717 |
| without_skill | 1 | 0 | 5/7 | skipped: the version with the skill passed more checks (7 of 7 vs 5 of 7) | 0.4133 / 0.4133 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6717 / 0.6717 | 0.4133 / 0.4133 | +0.2583 | +0.2583 |
| num_turns | 19 / 19 | 7 / 7 | +12 | +12 |
| duration_ms | 126433 / 126433 | 96961 / 96961 | +29472 | +29472 |
| input_tokens | 28 / 28 | 16 / 16 | +12 | +12 |
| output_tokens | 7858 / 7858 | 6470 / 6470 | +1388 | +1388 |
| cache_creation_input_tokens | 50455 / 50455 | 28148 / 28148 | +22307 | +22307 |
| cache_read_input_tokens | 486954 / 486954 | 243581 / 243581 | +243373 | +243373 |
| tool_errors | 5 / 5 | 3 / 3 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 0/1 |
| signing-on-runner | 1/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
