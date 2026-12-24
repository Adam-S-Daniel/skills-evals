# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T124301Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T124138Z-3cbd31; started 2026-12-24T12:43:01Z, ended 2026-12-24T12:44:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.83 over 4 call(s); agent $0.60, judge $0.23, guard $0.00; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.60 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.3523 / 0.3523 |
| without_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.2479 / 0.2479 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3523 / 0.3523 | 0.2479 / 0.2479 | +0.1044 | +0.1044 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 35251 / 35251 | 32892 / 32892 | +2359 | +2359 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4032 / 4032 | 3872 / 3872 | +160 | +160 |
| cache_creation_input_tokens | 30529 / 30529 | 17722 / 17722 | +12807 | +12807 |
| cache_read_input_tokens | 136953 / 136953 | 143153 / 143153 | -6200 | -6200 |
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
