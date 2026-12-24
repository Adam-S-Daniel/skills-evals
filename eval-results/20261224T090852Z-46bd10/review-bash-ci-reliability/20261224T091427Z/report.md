# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T091427Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T090852Z-46bd10; started 2026-12-24T09:14:27Z, ended 2026-12-24T09:16:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.86 over 2 call(s); agent $0.86, judge $0.00, guard $0.00; last agent call $0.39
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.86 at the legacy rate

## Fixture: release-pipeline (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | skipped: the version with the skill passed more checks (11 of 11 vs 7 of 11) | 0.4765 / 0.4765 |
| without_skill | 1 | 0 | 7/11 | skipped: the version with the skill passed more checks (11 of 11 vs 7 of 11) | 0.3856 / 0.3856 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4765 / 0.4765 | 0.3856 / 0.3856 | +0.0910 | +0.0910 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 66162 / 66162 | 73261 / 73261 | -7099 | -7099 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 7671 / 7671 | 8500 / 8500 | -829 | -829 |
| cache_creation_input_tokens | 36752 / 36752 | 23143 / 23143 | +13609 | +13609 |
| cache_read_input_tokens | 145352 / 145352 | 151896 / 151896 | -6544 | -6544 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| process-substitution-error-propagates | 1/1 | 0/1 |
| grep-q-avoids-broken-pipe | 1/1 | 1/1 |
| gh-api-failure-not-swallowed | 1/1 | 1/1 |
| git-identity-configured | 1/1 | 1/1 |
| jq-guaranteed-or-replaced | 1/1 | 0/1 |
| version-read-does-not-depend-on-unguarded-jq | 1/1 | 0/1 |
| commit-signing-safe-for-ci | 1/1 | 0/1 |
| decoy-optional-cleanup-untouched | 1/1 | 1/1 |
| decoy-existing-set-e-untouched | 1/1 | 1/1 |
