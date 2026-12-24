# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T115926Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T115823Z-a372f8; started 2026-12-24T11:59:26Z, ended 2026-12-24T12:01:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.56 to 0.56, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.96 over 4 call(s); agent $0.71, judge $0.26, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.71 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 7.5 (7.5 to 7.5, 1 judged) | 0.4226 / 0.4226 |
| without_skill | 1 | 0 | 6/6 | 7.2 (7.2 to 7.2, 1 judged) | 0.2832 / 0.2832 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4226 / 0.4226 | 0.2832 / 0.2832 | +0.1394 | +0.1394 |
| num_turns | 8 / 8 | 4 / 4 | +4 | +4 |
| duration_ms | 68481 / 68481 | 46688 / 46688 | +21793 | +21793 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 5829 / 5829 | 5463 / 5463 | +366 | +366 |
| cache_creation_input_tokens | 33701 / 33701 | 18176 / 18176 | +15525 | +15525 |
| cache_read_input_tokens | 181578 / 181578 | 142306 / 142306 | +39272 | +39272 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
