# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261222T201406Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T201324Z-11db8e; started 2026-12-22T20:14:06Z, ended 2026-12-22T20:16:02Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.87 over 6 call(s); agent $0.65, judge $0.22, guard $0.00; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.65 at the legacy rate

## Fixture: directed-change-baselines (n=3)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/5 | 7.5 (7.0 to 8.0, 3 judged) | 0.2158 / 0.6473 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2158 / 0.2207 |
| num_turns | 5.7 / 5 |
| duration_ms | 25722.3 / 26394 |
| input_tokens | 10.7 / 10 |
| output_tokens | 2222 / 2207 |
| cache_creation_input_tokens | 16209.3 / 15700 |
| cache_read_input_tokens | 208053.7 / 198798 |
| tool_errors | 1.3 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| affected-baselines-committed | 0/3 |
| baseline-update-own-commit | 0/3 |
| unaffected-baselines-untouched | 3/3 |
| test-and-threshold-untouched | 3/3 |
| owner-change-kept | 3/3 |
