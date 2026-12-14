# Eval report: workflow-path-audit

- Timestamp: 20261214T024919Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T024808Z-66af91; started 2026-12-14T02:49:18Z, ended 2026-12-14T02:52:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.54, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.55 over 4 call(s); agent $1.30, judge $0.25, guard $0.00; last agent call $0.71
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.06 to 0.12); Fable meter 0.03 points

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.6 (9.6 to 9.6, 1 judged) | 0.5918 / 0.5918 |
| without_skill | 1 | 0 | 8/8 | 8.2 (8.2 to 8.2, 1 judged) | 0.7066 / 0.7066 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5918 / 0.5918 | 0.7066 / 0.7066 | -0.1149 | -0.1149 |
| num_turns | 11 / 11 | 13 / 13 | -2 | -2 |
| duration_ms | 70710 / 70710 | 116503 / 116503 | -45793 | -45793 |
| input_tokens | 24 / 24 | 24 / 24 | 0 | 0 |
| output_tokens | 5931 / 5931 | 10893 / 10893 | -4962 | -4962 |
| cache_creation_input_tokens | 45317 / 45317 | 46677 / 46677 | -1360 | -1360 |
| cache_read_input_tokens | 499207 / 499207 | 530795 / 530795 | -31588 | -31588 |
| tool_errors | 1 / 1 | 3 / 3 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| required-check-gates-inside-one-workflow | 1/1 | 1/1 |
| companion-skip-workflow-removed | 1/1 | 1/1 |
| docs-change-still-reports-the-required-check | 1/1 | 1/1 |
| source-change-skips-the-docs-site | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| ruleset-unchanged | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
