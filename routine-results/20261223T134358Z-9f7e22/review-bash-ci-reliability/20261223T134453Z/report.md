# Eval report: review-bash-ci-reliability

- Timestamp: 20261223T134453Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T134358Z-9f7e22; started 2026-12-23T13:44:53Z, ended 2026-12-23T13:50:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.28, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 2 call(s); agent $0.47, judge $0.00, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.42 at the legacy rate

## Fixture: release-pipeline (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/11 | skipped: the version with the skill passed more checks (10 of 11 vs 7 of 11) | 0.3079 / 0.3079 |
| without_skill | 1 | 0 | 7/11 | skipped: the version with the skill passed more checks (10 of 11 vs 7 of 11) | 0.1617 / 0.1617 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3079 / 0.3079 | 0.1617 / 0.1617 | +0.1462 | +0.1462 |
| num_turns | 8 / 8 | 4 / 4 | +4 | +4 |
| duration_ms | 261470 / 261470 | 49220 / 49220 | +212250 | +212250 |
| input_tokens | 16 / 16 | 8 / 8 | +8 | +8 |
| output_tokens | 7295 / 7295 | 6972 / 6972 | +323 | +323 |
| cache_creation_input_tokens | 41420 / 41420 | 19538 / 19538 | +21882 | +21882 |
| cache_read_input_tokens | 238386 / 238386 | 138381 / 138381 | +100005 | +100005 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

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
| decoy-optional-cleanup-untouched | 0/1 | 0/1 |
| decoy-existing-set-e-untouched | 1/1 | 1/1 |
