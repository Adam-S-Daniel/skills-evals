# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T153242Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261222T153154Z-26e383; started 2026-12-22T15:32:42Z, ended 2026-12-22T15:35:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.17 to 0.17, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.64 over 4 call(s); agent $1.36, judge $0.29, guard $0.00; last agent call $0.75
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.13 points of the weekly meter (0.12 to 0.13); Fable meter 0.04 points; 4 role total(s) without token counts priced from $1.36 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_skill=claude-opus-5-6, claude-sonnet-5-6; without_skill=claude-opus-5-6, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.6047 / 0.6047 |
| without_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.7506 / 0.7506 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6047 / 0.6047 | 0.7506 / 0.7506 | -0.1459 | -0.1459 |
| num_turns | 8 / 8 | 10 / 10 | -2 | -2 |
| duration_ms | 68195 / 68195 | 89192 / 89192 | -20997 | -20997 |
| input_tokens | 16 / 16 | 24 / 24 | -8 | -8 |
| output_tokens | 4864 / 4864 | 5716 / 5716 | -852 | -852 |
| cache_creation_input_tokens | 33685 / 33685 | 46710 / 46710 | -13025 | -13025 |
| cache_read_input_tokens | 223219 / 223219 | 389230 / 389230 | -166011 | -166011 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| every-drifted-file-reported | 1/1 | 1/1 |
| unowned-template-not-fatal | 1/1 | 1/1 |
| clean-tree-still-passes | 1/1 | 1/1 |
| drift-and-missing-still-fail | 1/1 | 1/1 |
| config-data-untouched | 1/1 | 1/1 |
