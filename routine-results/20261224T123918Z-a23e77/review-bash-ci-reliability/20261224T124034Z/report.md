# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T124034Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T123918Z-a23e77; started 2026-12-24T12:40:34Z, ended 2026-12-24T12:42:32Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.87 over 4 call(s); agent $0.61, judge $0.25, guard $0.00; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.61 at the legacy rate

## Fixture: chained-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 4.6 (4.6 to 4.6, 1 judged) | 0.3657 / 0.3657 |
| without_skill | 1 | 0 | 6/6 | 4.8 (4.8 to 4.8, 1 judged) | 0.2482 / 0.2482 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3657 / 0.3657 | 0.2482 / 0.2482 | +0.1174 | +0.1174 |
| num_turns | 5 / 5 | 3 / 3 | +2 | +2 |
| duration_ms | 41659 / 41659 | 39860 / 39860 | +1799 | +1799 |
| input_tokens | 8 / 8 | 6 / 6 | +2 | +2 |
| output_tokens | 5103 / 5103 | 4752 / 4752 | +351 | +351 |
| cache_creation_input_tokens | 30608 / 30608 | 16604 / 16604 | +14004 | +14004 |
| cache_read_input_tokens | 93494 / 93494 | 101728 / 101728 | -8234 | -8234 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| run-id-captured-clean | 1/1 | 1/1 |
| failed-run-reports-conclusion | 1/1 | 1/1 |
| failed-run-still-fails-the-job | 1/1 | 1/1 |
| workflow-still-dispatched | 1/1 | 1/1 |
