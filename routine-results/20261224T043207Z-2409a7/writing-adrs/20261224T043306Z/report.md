# Eval report: writing-adrs

- Timestamp: 20261224T043306Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T043207Z-2409a7; started 2026-12-24T04:33:06Z, ended 2026-12-24T04:34:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 2 call(s); agent $0.63, judge $0.00, guard $0.00; last agent call $0.30
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.63 at the legacy rate

## Fixture: pr-body-outgrows-itself (n=1)

- Prompt: I'm opening a PR for the change to config/retry.yaml: failed SMS sends used to back off exponentially and now retry on a fixed 30-second interval. That looks like a downgrade, and I know reviewers will ask why. The reason: the SMS gateway rate-limits by API key over a sliding window and treats any burst as abuse. After the March outage, exponential backoff with jitter made thousands of queued sends retry in the same few seconds, the gateway blocked our key for an hour, and no passcodes went out. A fixed interval spreads the retries evenly. Two things we ruled out: capping the backoff at 60 seconds still bunches the retries after a long outage, and a client-side token bucket can't work because three other services share the same API key, so our service can't see the gateway's real count. Please write the PR description in PR_BODY.md.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 14/14 | skipped: the version with the skill passed more checks (14 of 14 vs 13 of 14) | 0.3309 / 0.3309 |
| without_skill | 1 | 0 | 13/14 | skipped: the version with the skill passed more checks (14 of 14 vs 13 of 14) | 0.3010 / 0.3010 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3309 / 0.3309 | 0.3010 / 0.3010 | +0.0299 | +0.0299 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 26490 / 26490 | 25826 / 25826 | +664 | +664 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 2830 / 2830 | 2720 / 2720 | +110 | +110 |
| cache_creation_input_tokens | 30914 / 30914 | 27508 / 27508 | +3406 | +3406 |
| cache_read_input_tokens | 134964 / 134964 | 132670 / 132670 | +2294 | +2294 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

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
