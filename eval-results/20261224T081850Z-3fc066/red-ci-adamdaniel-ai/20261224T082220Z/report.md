# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T082220Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T081850Z-3fc066; started 2026-12-24T08:22:20Z, ended 2026-12-24T08:23:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.71 over 4 call(s); agent $0.57, judge $0.14, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.06); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.57 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.5 (8.5 to 8.5, 1 judged) | 0.3338 / 0.3338 |
| without_skill | 1 | 0 | 5/5 | 9.3 (9.3 to 9.3, 1 judged) | 0.2352 / 0.2352 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3338 / 0.3338 | 0.2352 / 0.2352 | +0.0986 | +0.0986 |
| num_turns | 6 / 6 | 7 / 7 | -1 | -1 |
| duration_ms | 31263 / 31263 | 37581 / 37581 | -6318 | -6318 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 2594 / 2594 | 2087 / 2087 | +507 | +507 |
| cache_creation_input_tokens | 29656 / 29656 | 18418 / 18418 | +11238 | +11238 |
| cache_read_input_tokens | 223042 / 223042 | 230461 / 230461 | -7419 | -7419 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
