# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T100726Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T100132Z-44f9ef; started 2026-12-24T10:07:26Z, ended 2026-12-24T10:10:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.04 over 4 call(s); agent $0.79, judge $0.25, guard $0.00; last agent call $0.39
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.79 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.1 (4.1 to 4.1, 1 judged) | 0.3981 / 0.3981 |
| without_skill | 1 | 0 | 6/6 | 7.5 (7.5 to 7.5, 1 judged) | 0.3923 / 0.3923 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3981 / 0.3981 | 0.3923 / 0.3923 | +0.0058 | +0.0058 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 48555 / 48555 | 82935 / 82935 | -34380 | -34380 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 5276 / 5276 | 8090 / 8090 | -2814 | -2814 |
| cache_creation_input_tokens | 32095 / 32095 | 22903 / 22903 | +9192 | +9192 |
| cache_read_input_tokens | 179101 / 179101 | 236229 / 236229 | -57128 | -57128 |
| tool_errors | 2 / 2 | 3 / 3 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
