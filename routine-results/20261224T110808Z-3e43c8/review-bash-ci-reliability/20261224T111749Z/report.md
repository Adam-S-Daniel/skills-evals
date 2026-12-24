# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T111749Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T110808Z-3e43c8; started 2026-12-24T11:17:49Z, ended 2026-12-24T11:20:26Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.54, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.97 over 4 call(s); agent $0.72, judge $0.25, guard $0.00; last agent call $0.27
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.72 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 7.3 (7.3 to 7.3, 1 judged) | 0.4503 / 0.4503 |
| without_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.2684 / 0.2684 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4503 / 0.4503 | 0.2684 / 0.2684 | +0.1819 | +0.1819 |
| num_turns | 9 / 9 | 3 / 3 | +6 | +6 |
| duration_ms | 78432 / 78432 | 43963 / 43963 | +34469 | +34469 |
| input_tokens | 14 / 14 | 6 / 6 | +8 | +8 |
| output_tokens | 6525 / 6525 | 5126 / 5126 | +1399 | +1399 |
| cache_creation_input_tokens | 34373 / 34373 | 18186 / 18186 | +16187 | +16187 |
| cache_read_input_tokens | 223797 / 223797 | 101742 / 101742 | +122055 | +122055 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
