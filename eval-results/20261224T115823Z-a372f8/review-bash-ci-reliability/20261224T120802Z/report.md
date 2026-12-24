# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T120802Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T115823Z-a372f8; started 2026-12-24T12:08:02Z, ended 2026-12-24T12:10:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.98 over 4 call(s); agent $0.73, judge $0.24, guard $0.00; last agent call $0.27
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.73 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 6.8 (6.8 to 6.8, 1 judged) | 0.4597 / 0.4597 |
| without_skill | 1 | 0 | 6/6 | 4.6 (4.6 to 4.6, 1 judged) | 0.2739 / 0.2739 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4597 / 0.4597 | 0.2739 / 0.2739 | +0.1858 | +0.1858 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 82531 / 82531 | 48184 / 48184 | +34347 | +34347 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 7085 / 7085 | 5028 / 5028 | +2057 | +2057 |
| cache_creation_input_tokens | 34159 / 34159 | 18116 / 18116 | +16043 | +16043 |
| cache_read_input_tokens | 223234 / 223234 | 141822 / 141822 | +81412 | +81412 |
| tool_errors | 3 / 3 | 2 / 2 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
