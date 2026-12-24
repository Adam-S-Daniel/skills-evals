# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T123053Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T122136Z-a928b1; started 2026-12-24T12:30:53Z, ended 2026-12-24T12:32:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 4 call(s); agent $0.35, judge $0.05, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.40 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.3 (9.3 to 9.3, 1 judged) | 0.1938 / 0.1938 |
| without_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.1558 / 0.1558 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1938 / 0.1938 | 0.1558 / 0.1558 | +0.0380 | +0.0380 |
| num_turns | 8 / 8 | 12 / 12 | -4 | -4 |
| duration_ms | 30677 / 30677 | 48063 / 48063 | -17386 | -17386 |
| input_tokens | 16 / 16 | 16 / 16 | 0 | 0 |
| output_tokens | 3868 / 3868 | 3711 / 3711 | +157 | +157 |
| cache_creation_input_tokens | 30916 / 30916 | 21461 / 21461 | +9455 | +9455 |
| cache_read_input_tokens | 314465 / 314465 | 328161 / 328161 | -13696 | -13696 |
| tool_errors | 3 / 3 | 2 / 2 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
