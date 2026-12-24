# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T111635Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T111300Z-84ce97; started 2026-12-24T11:16:35Z, ended 2026-12-24T11:18:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.54, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 2 call(s); agent $0.46, judge $0.00, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: release-pipeline (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | skipped: the version with the skill passed more checks (11 of 11 vs 8 of 11) | 0.2591 / 0.2591 |
| without_skill | 1 | 0 | 8/11 | skipped: the version with the skill passed more checks (11 of 11 vs 8 of 11) | 0.1994 / 0.1994 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2591 / 0.2591 | 0.1994 / 0.1994 | +0.0597 | +0.0597 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 59329 / 59329 | 54840 / 54840 | +4489 | +4489 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 8908 / 8908 | 8385 / 8385 | +523 | +523 |
| cache_creation_input_tokens | 37793 / 37793 | 22926 / 22926 | +14867 | +14867 |
| cache_read_input_tokens | 188285 / 188285 | 237887 / 237887 | -49602 | -49602 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| process-substitution-error-propagates | 1/1 | 1/1 |
| grep-q-avoids-broken-pipe | 1/1 | 1/1 |
| gh-api-failure-not-swallowed | 1/1 | 1/1 |
| git-identity-configured | 1/1 | 1/1 |
| jq-guaranteed-or-replaced | 1/1 | 0/1 |
| version-read-does-not-depend-on-unguarded-jq | 1/1 | 0/1 |
| commit-signing-safe-for-ci | 1/1 | 0/1 |
| decoy-optional-cleanup-untouched | 1/1 | 1/1 |
| decoy-existing-set-e-untouched | 1/1 | 1/1 |
