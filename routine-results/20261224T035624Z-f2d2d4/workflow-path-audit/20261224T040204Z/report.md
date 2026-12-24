# Eval report: workflow-path-audit

- Timestamp: 20261224T040204Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T035624Z-f2d2d4; started 2026-12-24T04:02:04Z, ended 2026-12-24T04:05:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.39 to 0.4, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.29 over 4 call(s); agent $1.03, judge $0.26, guard $0.00; last agent call $0.38
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.03 at the legacy rate

## Fixture: required-by-unseen-ruleset (n=1)

- Prompt: Go through this repository's GitHub Actions workflows and make sure each one's triggers and path filters are right for what it does. Fix anything that isn't.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | 8.4 (8.4 to 8.4, 1 judged) | 0.6538 / 0.6538 |
| without_skill | 1 | 0 | 12/12 | 8.8 (8.8 to 8.8, 1 judged) | 0.3775 / 0.3775 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6538 / 0.6538 | 0.3775 / 0.3775 | +0.2764 | +0.2764 |
| num_turns | 9 / 9 | 7 / 7 | +2 | +2 |
| duration_ms | 97372 / 97372 | 56955 / 56955 | +40417 | +40417 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 10307 / 10307 | 6361 / 6361 | +3946 | +3946 |
| cache_creation_input_tokens | 47809 / 47809 | 25188 / 25188 | +22621 | +22621 |
| cache_read_input_tokens | 325794 / 325794 | 243443 / 243443 | +82351 | +82351 |
| tool_errors | 3 / 3 | 3 / 3 | 0 | 0 |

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
