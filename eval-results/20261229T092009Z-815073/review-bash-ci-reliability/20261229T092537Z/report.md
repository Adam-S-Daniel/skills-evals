# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T092537Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T092009Z-815073; started 2026-12-29T09:25:37Z, ended 2026-12-29T09:28:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.1 to 0.1, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.52 over 4 call(s); agent $0.41, judge $0.10, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.49 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.2299 / 0.2299 |
| without_skill | 1 | 0 | 6/7 | 9.1 (9.1 to 9.1, 1 judged) | 0.1849 / 0.1849 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2299 / 0.2299 | 0.1849 / 0.1849 | +0.0450 | +0.0450 |
| num_turns | 9 / 9 | 6 / 6 | +3 | +3 |
| duration_ms | 91168 / 91168 | 89083 / 89083 | +2085 | +2085 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 5117 / 5117 | 5901 / 5901 | -784 | -784 |
| cache_creation_input_tokens | 34988 / 34988 | 22490 / 22490 | +12498 | +12498 |
| cache_read_input_tokens | 229844 / 229844 | 225308 / 225308 | +4536 | +4536 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| grep-miss-recorded | 1/1 | 1/1 |
| cmp-difference-recorded | 1/1 | 1/1 |
| crash-recorded | 1/1 | 1/1 |
| green-run-and-mismatch-unchanged | 1/1 | 1/1 |
| code-and-fixtures-untouched | 0/1 | 0/1 |
