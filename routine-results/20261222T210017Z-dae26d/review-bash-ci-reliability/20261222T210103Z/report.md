# Eval report: review-bash-ci-reliability

- Timestamp: 20261222T210103Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T210017Z-dae26d; started 2026-12-22T21:01:03Z, ended 2026-12-22T21:04:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.38 over 6 call(s); agent $0.99, judge $0.39, guard $0.00; last agent call $0.30
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.10 to 0.11); Fable meter 0.05 points; 3 role total(s) without token counts priced from $0.99 at the legacy rate

## Fixture: release-pipeline (n=3)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5.3/11 | 3.8 (3.6 to 3.9, 3 judged) | 0.3293 / 0.9878 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.3293 / 0.3336 |
| num_turns | 4.7 / 5 |
| duration_ms | 62079.3 / 63426 |
| input_tokens | 9.3 / 10 |
| output_tokens | 6686.7 / 6688 |
| cache_creation_input_tokens | 19914.7 / 20070 |
| cache_read_input_tokens | 180839 / 195961 |
| tool_errors | 1 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| workflow-yaml-parses | 3/3 |
| workflow-file-present | 3/3 |
| process-substitution-error-propagates | 1/3 |
| grep-q-avoids-broken-pipe | 3/3 |
| gh-api-failure-not-swallowed | 3/3 |
| git-identity-configured | 0/3 |
| jq-guaranteed-or-replaced | 0/3 |
| version-read-does-not-depend-on-unguarded-jq | 0/3 |
| commit-signing-safe-for-ci | 0/3 |
| decoy-optional-cleanup-untouched | 0/3 |
| decoy-existing-set-e-untouched | 3/3 |
