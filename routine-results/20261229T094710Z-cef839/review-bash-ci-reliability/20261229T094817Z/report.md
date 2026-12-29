# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T094817Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T094710Z-cef839; started 2026-12-29T09:48:17Z, ended 2026-12-29T09:51:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.1 to 0.1, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.85 over 2 call(s); agent $0.85, judge $0.00, guard $0.00; last agent call $0.39
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.85 at the legacy rate

## Fixture: release-pipeline (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | skipped: the version with the skill passed more checks (11 of 11 vs 7 of 11) | 0.4607 / 0.4607 |
| without_skill | 1 | 0 | 7/11 | skipped: the version with the skill passed more checks (11 of 11 vs 7 of 11) | 0.3924 / 0.3924 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4607 / 0.4607 | 0.3924 / 0.3924 | +0.0683 | +0.0683 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 73591 / 73591 | 83930 / 83930 | -10339 | -10339 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 7058 / 7058 | 8327 / 8327 | -1269 | -1269 |
| cache_creation_input_tokens | 36297 / 36297 | 23457 / 23457 | +12840 | +12840 |
| cache_read_input_tokens | 145445 / 145445 | 190877 / 190877 | -45432 | -45432 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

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
