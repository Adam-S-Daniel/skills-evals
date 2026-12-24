# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T082536Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T081850Z-3fc066; started 2026-12-24T08:25:36Z, ended 2026-12-24T08:26:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.49, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.71 over 4 call(s); agent $0.58, judge $0.14, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.58 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.3 (9.3 to 9.3, 1 judged) | 0.3430 / 0.3430 |
| without_skill | 1 | 0 | 5/5 | 9.7 (9.7 to 9.7, 1 judged) | 0.2333 / 0.2333 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3430 / 0.3430 | 0.2333 / 0.2333 | +0.1096 | +0.1096 |
| num_turns | 9 / 9 | 5 / 5 | +4 | +4 |
| duration_ms | 25517 / 25517 | 26147 / 26147 | -630 | -630 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 2639 / 2639 | 2108 / 2108 | +531 | +531 |
| cache_creation_input_tokens | 30600 / 30600 | 19046 / 19046 | +11554 | +11554 |
| cache_read_input_tokens | 226704 / 226704 | 193835 / 193835 | +32869 | +32869 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
