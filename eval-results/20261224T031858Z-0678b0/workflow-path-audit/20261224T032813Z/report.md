# Eval report: workflow-path-audit

- Timestamp: 20261224T032813Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031858Z-0678b0; started 2026-12-24T03:28:13Z, ended 2026-12-24T03:30:19Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.38 to 0.38, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.97 over 4 call(s); agent $0.75, judge $0.22, guard $0.00; last agent call $0.34
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.75 at the legacy rate

## Fixture: companion-skip-pair (n=1)

- Prompt: Check that the path filters on this repo's GitHub Actions workflows are right, and fix whatever isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.4 (9.4 to 9.4, 1 judged) | 0.4034 / 0.4034 |
| without_skill | 1 | 0 | 8/8 | 8.4 (8.4 to 8.4, 1 judged) | 0.3425 / 0.3425 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4034 / 0.4034 | 0.3425 / 0.3425 | +0.0610 | +0.0610 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 37361 / 37361 | 60525 / 60525 | -23164 | -23164 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 4011 / 4011 | 5782 / 5782 | -1771 | -1771 |
| cache_creation_input_tokens | 35585 / 35585 | 23506 / 23506 | +12079 | +12079 |
| cache_read_input_tokens | 192459 / 192459 | 193808 / 193808 | -1349 | -1349 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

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
