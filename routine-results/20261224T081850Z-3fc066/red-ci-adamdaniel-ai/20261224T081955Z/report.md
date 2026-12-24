# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T081955Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T081850Z-3fc066; started 2026-12-24T08:19:55Z, ended 2026-12-24T08:21:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.69 over 4 call(s); agent $0.56, judge $0.13, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.06); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.56 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.7 (8.7 to 8.7, 1 judged) | 0.3215 / 0.3215 |
| without_skill | 1 | 0 | 5/5 | 8.7 (8.7 to 8.7, 1 judged) | 0.2343 / 0.2343 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3215 / 0.3215 | 0.2343 / 0.2343 | +0.0872 | +0.0872 |
| num_turns | 5 / 5 | 7 / 7 | -2 | -2 |
| duration_ms | 21301 / 21301 | 24531 / 24531 | -3230 | -3230 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 2251 / 2251 | 2014 / 2014 | +237 | +237 |
| cache_creation_input_tokens | 29993 / 29993 | 18398 / 18398 | +11595 | +11595 |
| cache_read_input_tokens | 182348 / 182348 | 233732 / 233732 | -51384 | -51384 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
