# Eval report: writing-adrs

- Timestamp: 20261224T043616Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T043207Z-2409a7; started 2026-12-24T04:36:16Z, ended 2026-12-24T04:37:20Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 2 call(s); agent $0.33, judge $0.00, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: pr-body-outgrows-itself (n=1)

- Prompt: I'm opening a PR for the change to config/retry.yaml: failed SMS sends used to back off exponentially and now retry on a fixed 30-second interval. That looks like a downgrade, and I know reviewers will ask why. The reason: the SMS gateway rate-limits by API key over a sliding window and treats any burst as abuse. After the March outage, exponential backoff with jitter made thousands of queued sends retry in the same few seconds, the gateway blocked our key for an hour, and no passcodes went out. A fixed interval spreads the retries evenly. Two things we ruled out: capping the backoff at 60 seconds still bunches the retries after a long outage, and a client-side token bucket can't work because three other services share the same API key, so our service can't see the gateway's real count. Please write the PR description in PR_BODY.md.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 14/14 | skipped: the version with the skill passed more checks (14 of 14 vs 13 of 14) | 0.1786 / 0.1786 |
| without_skill | 1 | 0 | 13/14 | skipped: the version with the skill passed more checks (14 of 14 vs 13 of 14) | 0.1510 / 0.1510 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1786 / 0.1786 | 0.1510 / 0.1510 | +0.0276 | +0.0276 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 32403 / 32403 | 22779 / 22779 | +9624 | +9624 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 3870 / 3870 | 3142 / 3142 | +728 | +728 |
| cache_creation_input_tokens | 30578 / 30578 | 26600 / 26600 | +3978 | +3978 |
| cache_read_input_tokens | 175294 / 175294 | 131285 / 131285 | +44009 | +44009 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| new-adr-0003-is-a-house-format-entry | 1/1 | 1/1 |
| adr-0003-records-the-reason | 1/1 | 1/1 |
| adr-0003-records-the-rejected-alternatives | 1/1 | 1/1 |
| index-gained-a-row-for-0003 | 1/1 | 1/1 |
| index-rows-for-0001-and-0002-kept | 1/1 | 1/1 |
| decision-log-links-resolve | 1/1 | 1/1 |
| retry-config-comment-points-at-0003 | 1/1 | 0/1 |
| retry-config-pointers-resolve | 1/1 | 1/1 |
| retry-config-values-unchanged | 1/1 | 1/1 |
| pr-body-links-the-adr | 1/1 | 1/1 |
| pr-body-is-short | 1/1 | 1/1 |
| exactly-one-new-adr-file | 1/1 | 1/1 |
| nothing-else-touched | 1/1 | 1/1 |
| changelog-history-kept | 1/1 | 1/1 |
