# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T101835Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T101401Z-cb4b02; started 2026-12-24T10:18:35Z, ended 2026-12-24T10:20:28Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.86 over 4 call(s); agent $0.62, judge $0.24, guard $0.00; last agent call $0.26
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.62 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.6 (7.6 to 7.6, 1 judged) | 0.3639 / 0.3639 |
| without_skill | 1 | 0 | 7/7 | 7.6 (7.6 to 7.6, 1 judged) | 0.2591 / 0.2591 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3639 / 0.3639 | 0.2591 / 0.2591 | +0.1047 | +0.1047 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 40789 / 40789 | 38959 / 38959 | +1830 | +1830 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4120 / 4120 | 4470 / 4470 | -350 | -350 |
| cache_creation_input_tokens | 31752 / 31752 | 17668 / 17668 | +14084 | +14084 |
| cache_read_input_tokens | 137072 / 137072 | 141800 / 141800 | -4728 | -4728 |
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
