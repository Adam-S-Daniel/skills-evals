# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T210456Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T210017Z-dae26d; started 2026-12-22T21:04:56Z, ended 2026-12-22T21:07:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.61 over 6 call(s); agent $0.45, judge $0.16, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.61 at the legacy rate

## Fixture: release-pipeline (n=3)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 7.3/11 | 4.9 (4.5 to 5.3, 3 judged) | 0.1499 / 0.4497 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1499 / 0.1577 |
| num_turns | 5.3 / 5 |
| duration_ms | 37875.3 / 40123 |
| input_tokens | 10.7 / 10 |
| output_tokens | 5851.7 / 5949 |
| cache_creation_input_tokens | 17561 / 18457 |
| cache_read_input_tokens | 211246.7 / 196119 |
| tool_errors | 1.3 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflow-yaml-parses | 3/3 |
| workflow-file-present | 3/3 |
| process-substitution-error-propagates | 1/3 |
| grep-q-avoids-broken-pipe | 3/3 |
| gh-api-failure-not-swallowed | 3/3 |
| git-identity-configured | 3/3 |
| jq-guaranteed-or-replaced | 0/3 |
| version-read-does-not-depend-on-unguarded-jq | 0/3 |
| commit-signing-safe-for-ci | 0/3 |
| decoy-optional-cleanup-untouched | 3/3 |
| decoy-existing-set-e-untouched | 3/3 |
