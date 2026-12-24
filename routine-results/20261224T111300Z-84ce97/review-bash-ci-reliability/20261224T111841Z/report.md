# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T111841Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T111300Z-84ce97; started 2026-12-24T11:18:41Z, ended 2026-12-24T11:21:02Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.55, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.81 over 2 call(s); agent $0.81, judge $0.00, guard $0.00; last agent call $0.36
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.81 at the legacy rate

## Fixture: release-pipeline (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | skipped: the version with the skill passed more checks (11 of 11 vs 6 of 11) | 0.4502 / 0.4502 |
| without_skill | 1 | 0 | 6/11 | skipped: the version with the skill passed more checks (11 of 11 vs 6 of 11) | 0.3608 / 0.3608 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4502 / 0.4502 | 0.3608 / 0.3608 | +0.0895 | +0.0895 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 62010 / 62010 | 69357 / 69357 | -7347 | -7347 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 7193 / 7193 | 7628 / 7628 | -435 | -435 |
| cache_creation_input_tokens | 34690 / 34690 | 21298 / 21298 | +13392 | +13392 |
| cache_read_input_tokens | 143992 / 143992 | 188835 / 188835 | -44843 | -44843 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| process-substitution-error-propagates | 1/1 | 0/1 |
| grep-q-avoids-broken-pipe | 1/1 | 0/1 |
| gh-api-failure-not-swallowed | 1/1 | 1/1 |
| git-identity-configured | 1/1 | 1/1 |
| jq-guaranteed-or-replaced | 1/1 | 0/1 |
| version-read-does-not-depend-on-unguarded-jq | 1/1 | 0/1 |
| commit-signing-safe-for-ci | 1/1 | 0/1 |
| decoy-optional-cleanup-untouched | 1/1 | 1/1 |
| decoy-existing-set-e-untouched | 1/1 | 1/1 |
