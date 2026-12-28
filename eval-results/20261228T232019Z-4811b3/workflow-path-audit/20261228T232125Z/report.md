# Eval report: workflow-path-audit

- Timestamp: 20261228T232125Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T232019Z-4811b3; started 2026-12-28T23:21:25Z, ended 2026-12-28T23:23:58Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.14 over 4 call(s); agent $0.87, judge $0.27, guard $0.00; last agent call $0.38
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.09); Fable meter 0.04 points; 2 role total(s) without token counts priced from $0.87 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.4 (8.4 to 8.4, 1 judged) | 0.4898 / 0.4898 |
| without_skill | 1 | 0 | 12/12 | 7.8 (7.8 to 7.8, 1 judged) | 0.3817 / 0.3817 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4898 / 0.4898 | 0.3817 / 0.3817 | +0.1081 | +0.1081 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 50779 / 50779 | 64599 / 64599 | -13820 | -13820 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 5525 / 5525 | 6554 / 6554 | -1029 | -1029 |
| cache_creation_input_tokens | 42319 / 42319 | 26181 / 26181 | +16138 | +16138 |
| cache_read_input_tokens | 203693 / 203693 | 205681 / 205681 | -1988 | -1988 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| docs-change-still-reports-ci | 1/1 | 1/1 |
| unit-reports-and-skips-on-docs-only | 1/1 | 1/1 |
| lint-reports-and-skips-on-readme-only | 1/1 | 1/1 |
| unit-runs-on-lockfile-bump | 1/1 | 1/1 |
| lint-runs-on-config-change | 1/1 | 1/1 |
| readme-change-reports-ci-and-skips-docs | 1/1 | 1/1 |
| docs-change-runs-the-docs-build | 1/1 | 1/1 |
| source-change-skips-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
