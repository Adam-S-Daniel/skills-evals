# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T122901Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T122136Z-a928b1; started 2026-12-24T12:29:01Z, ended 2026-12-24T12:30:52Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.89 over 4 call(s); agent $0.75, judge $0.14, guard $0.00; last agent call $0.39
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.75 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.3 (9.3 to 9.3, 1 judged) | 0.3566 / 0.3566 |
| without_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.3939 / 0.3939 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3566 / 0.3566 | 0.3939 / 0.3939 | -0.0373 | -0.0373 |
| num_turns | 5 / 5 | 9 / 9 | -4 | -4 |
| duration_ms | 49300 / 49300 | 33775 / 33775 | +15525 | +15525 |
| input_tokens | 10 / 10 | 16 / 16 | -6 | -6 |
| output_tokens | 2810 / 2810 | 2786 / 2786 | +24 | +24 |
| cache_creation_input_tokens | 32952 / 32952 | 33903 / 33903 | -951 | -951 |
| cache_read_input_tokens | 183682 / 183682 | 334290 / 334290 | -150608 | -150608 |
| tool_errors | 1 / 1 | 3 / 3 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
