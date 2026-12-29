# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T095018Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T094902Z-5decda; started 2026-12-29T09:50:18Z, ended 2026-12-29T09:53:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.1 to 0.1, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.98 over 4 call(s); agent $0.72, judge $0.26, guard $0.00; last agent call $0.30
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.72 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.4178 / 0.4178 |
| without_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.2975 / 0.2975 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4178 / 0.4178 | 0.2975 / 0.2975 | +0.1203 | +0.1203 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 85591 / 85591 | 64681 / 64681 | +20910 | +20910 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 5439 / 5439 | 5528 / 5528 | -89 | -89 |
| cache_creation_input_tokens | 33034 / 33034 | 18789 / 18789 | +14245 | +14245 |
| cache_read_input_tokens | 223461 / 223461 | 182792 / 182792 | +40669 | +40669 |
| tool_errors | 3 / 3 | 1 / 1 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
