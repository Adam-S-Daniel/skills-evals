# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T123804Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T123659Z-60092e; started 2026-12-24T12:38:04Z, ended 2026-12-24T12:40:34Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.85 over 2 call(s); agent $0.85, judge $0.00, guard $0.00; last agent call $0.36
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.85 at the legacy rate

## Fixture: release-pipeline (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 11/11 | skipped: the version with the skill passed more checks (11 of 11 vs 8 of 11) | 0.4906 / 0.4906 |
| without_skill | 1 | 0 | 8/11 | skipped: the version with the skill passed more checks (11 of 11 vs 8 of 11) | 0.3641 / 0.3641 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4906 / 0.4906 | 0.3641 / 0.3641 | +0.1265 | +0.1265 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 70327 / 70327 | 68959 / 68959 | +1368 | +1368 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 8450 / 8450 | 7766 / 7766 | +684 | +684 |
| cache_creation_input_tokens | 36573 / 36573 | 22316 / 22316 | +14257 | +14257 |
| cache_read_input_tokens | 144795 / 144795 | 151190 / 151190 | -6395 | -6395 |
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
| decoy-optional-cleanup-untouched | 1/1 | 1/1 |
| decoy-existing-set-e-untouched | 1/1 | 1/1 |
