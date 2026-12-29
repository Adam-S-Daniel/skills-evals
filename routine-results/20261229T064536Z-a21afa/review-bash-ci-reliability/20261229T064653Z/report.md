# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T064653Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T064536Z-a21afa; started 2026-12-29T06:46:53Z, ended 2026-12-29T06:50:23Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.27 over 4 call(s); agent $1.00, judge $0.28, guard $0.00; last agent call $0.34
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.00 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 7.8 (7.8 to 7.8, 1 judged) | 0.6577 / 0.6577 |
| without_skill | 1 | 0 | 6/6 | 6.7 (6.7 to 6.7, 1 judged) | 0.3399 / 0.3399 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6577 / 0.6577 | 0.3399 / 0.3399 | +0.3178 | +0.3178 |
| num_turns | 10 / 10 | 6 / 6 | +4 | +4 |
| duration_ms | 112170 / 112170 | 69248 / 69248 | +42922 | +42922 |
| input_tokens | 18 / 18 | 12 / 12 | +6 | +6 |
| output_tokens | 8744 / 8744 | 6674 / 6674 | +2070 | +2070 |
| cache_creation_input_tokens | 52596 / 52596 | 20145 / 20145 | +32451 | +32451 |
| cache_read_input_tokens | 309820 / 309820 | 225923 / 225923 | +83897 | +83897 |
| tool_errors | 2 / 2 | 3 / 3 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
