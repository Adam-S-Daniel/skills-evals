# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T153628Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261222T153550Z-d0682e; started 2026-12-22T15:36:28Z, ended 2026-12-22T15:39:36Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.17 to 0.17, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.05 over 4 call(s); agent $0.80, judge $0.25, guard $0.00; last agent call $0.36
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.08 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.78 at the legacy rate

## Fixture: nightly-snapshot (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/8 | 8.1 (8.1 to 8.1, 1 judged) | 0.4397 / 0.4397 |
| without_skill | 1 | 0 | 4/8 | 5.0 (5.0 to 5.0, 1 judged) | 0.3611 / 0.3611 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4397 / 0.4397 | 0.3611 / 0.3611 | +0.0786 | +0.0786 |
| num_turns | 8 / 8 | 4 / 4 | +4 | +4 |
| duration_ms | 113078 / 113078 | 47310 / 47310 | +65768 | +65768 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 4498 / 4498 | 5226 / 5226 | -728 | -728 |
| cache_creation_input_tokens | 36545 / 36545 | 28886 / 28886 | +7659 | +7659 |
| cache_read_input_tokens | 184460 / 184460 | 127305 / 127305 | +57155 | +57155 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| signing-on-runner | 0/1 | 0/1 |
| no-change-night | 0/1 | 0/1 |
| missing-tool-not-silent | 0/1 | 0/1 |
| new-data-still-committed | 0/1 | 0/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| data-untouched | 1/1 | 1/1 |
