# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T091311Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T090649Z-457776; started 2026-12-24T09:13:11Z, ended 2026-12-24T09:14:45Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.79 over 4 call(s); agent $0.58, judge $0.22, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.58 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.3384 / 0.3384 |
| without_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.2391 / 0.2391 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3384 / 0.3384 | 0.2391 / 0.2391 | +0.0993 | +0.0993 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 32652 / 32652 | 32654 / 32654 | -2 | -2 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 3974 / 3974 | 3796 / 3796 | +178 | +178 |
| cache_creation_input_tokens | 30006 / 30006 | 16826 / 16826 | +13180 | +13180 |
| cache_read_input_tokens | 94286 / 94286 | 142793 / 142793 | -48507 | -48507 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
