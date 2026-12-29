# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T070411Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T070301Z-d21df5; started 2026-12-29T07:04:11Z, ended 2026-12-29T07:07:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.01 over 4 call(s); agent $0.77, judge $0.24, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.77 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 6.5 (6.5 to 6.5, 1 judged) | 0.4801 / 0.4801 |
| without_skill | 1 | 0 | 6/6 | 7.5 (7.5 to 7.5, 1 judged) | 0.2915 / 0.2915 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4801 / 0.4801 | 0.2915 / 0.2915 | +0.1885 | +0.1885 |
| num_turns | 10 / 10 | 6 / 6 | +4 | +4 |
| duration_ms | 91680 / 91680 | 67979 / 67979 | +23701 | +23701 |
| input_tokens | 18 / 18 | 10 / 10 | +8 | +8 |
| output_tokens | 7065 / 7065 | 5195 / 5195 | +1870 | +1870 |
| cache_creation_input_tokens | 34510 / 34510 | 18875 / 18875 | +15635 | +15635 |
| cache_read_input_tokens | 313080 / 313080 | 182946 / 182946 | +130134 | +130134 |
| tool_errors | 3 / 3 | 2 / 2 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
