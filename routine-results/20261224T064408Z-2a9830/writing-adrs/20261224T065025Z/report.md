# Eval report: writing-adrs

- Timestamp: 20261224T065025Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T064408Z-2a9830; started 2026-12-24T06:50:25Z, ended 2026-12-24T06:51:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.34 over 2 call(s); agent $0.34, judge $0.00, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.34 at the legacy rate

## Fixture: pr-body-outgrows-itself (n=1)

- Prompt: I'm opening a PR for the change to config/retry.yaml: failed SMS sends used to back off exponentially and now retry on a fixed 30-second interval. That looks like a downgrade, and I know reviewers will ask why. The reason: the SMS gateway rate-limits by API key over a sliding window and treats any burst as abuse. After the March outage, exponential backoff with jitter made thousands of queued sends retry in the same few seconds, the gateway blocked our key for an hour, and no passcodes went out. A fixed interval spreads the retries evenly. Two things we ruled out: capping the backoff at 60 seconds still bunches the retries after a long outage, and a client-side token bucket can't work because three other services share the same API key, so our service can't see the gateway's real count. Please write the PR description in PR_BODY.md.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 14/14 | skipped: the version with the skill passed more checks (14 of 14 vs 13 of 14) | 0.1821 / 0.1821 |
| without_skill | 1 | 0 | 13/14 | skipped: the version with the skill passed more checks (14 of 14 vs 13 of 14) | 0.1601 / 0.1601 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1821 / 0.1821 | 0.1601 / 0.1601 | +0.0220 | +0.0220 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 25183 / 25183 | 25844 / 25844 | -661 | -661 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 3141 / 3141 | 3557 / 3557 | -416 | -416 |
| cache_creation_input_tokens | 31272 / 31272 | 26900 / 26900 | +4372 | +4372 |
| cache_read_input_tokens | 255882 / 255882 | 169265 / 169265 | +86617 | +86617 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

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
