# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T122542Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T122136Z-a928b1; started 2026-12-24T12:25:42Z, ended 2026-12-24T12:27:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.82 over 4 call(s); agent $0.68, judge $0.14, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.68 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.4412 / 0.4412 |
| without_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.2374 / 0.2374 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4412 / 0.4412 | 0.2374 / 0.2374 | +0.2038 | +0.2038 |
| num_turns | 8 / 8 | 8 / 8 | 0 | 0 |
| duration_ms | 34652 / 34652 | 36716 / 36716 | -2064 | -2064 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 2070 / 2070 | 2430 / 2430 | -360 | -360 |
| cache_creation_input_tokens | 43322 / 43322 | 18802 / 18802 | +24520 | +24520 |
| cache_read_input_tokens | 265760 / 265760 | 191846 / 191846 | +73914 | +73914 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
