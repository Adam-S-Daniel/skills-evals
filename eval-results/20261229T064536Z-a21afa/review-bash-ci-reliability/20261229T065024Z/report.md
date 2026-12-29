# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T065024Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T064536Z-a21afa; started 2026-12-29T06:50:24Z, ended 2026-12-29T06:52:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.35, judge $0.10, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.0 (8.0 to 8.0, 1 judged) | 0.2078 / 0.2078 |
| without_skill | 1 | 0 | 6/6 | 7.7 (7.7 to 7.7, 1 judged) | 0.1396 / 0.1396 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2078 / 0.2078 | 0.1396 / 0.1396 | +0.0682 | +0.0682 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 45851 / 45851 | 38659 / 38659 | +7192 | +7192 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 5897 / 5897 | 5410 / 5410 | +487 | +487 |
| cache_creation_input_tokens | 31604 / 31604 | 16801 / 16801 | +14803 | +14803 |
| cache_read_input_tokens | 224275 / 224275 | 182959 / 182959 | +41316 | +41316 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
