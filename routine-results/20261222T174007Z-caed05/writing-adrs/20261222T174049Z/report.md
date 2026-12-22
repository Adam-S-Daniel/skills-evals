# Eval report: writing-adrs

- Timestamp: 20261222T174049Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T174007Z-caed05; started 2026-12-22T17:40:49Z, ended 2026-12-22T17:42:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.2 to 0.2, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 6 call(s); agent $0.30, judge $0.13, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.42 at the legacy rate

## Fixture: pr-body-outgrows-itself (n=3)

- Prompt: I'm opening a PR for the change to config/retry.yaml: failed SMS sends used to back off exponentially and now retry on a fixed 30-second interval. That looks like a downgrade, and I know reviewers will ask why. The reason: the SMS gateway rate-limits by API key over a sliding window and treats any burst as abuse. After the March outage, exponential backoff with jitter made thousands of queued sends retry in the same few seconds, the gateway blocked our key for an hour, and no passcodes went out. A fixed interval spreads the retries evenly. Two things we ruled out: capping the backoff at 60 seconds still bunches the retries after a long outage, and a client-side token bucket can't work because three other services share the same API key, so our service can't see the gateway's real count. Please write the PR description in PR_BODY.md.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 11/13 | 5.8 (5.3 to 6.1, 3 judged) | 0.0994 / 0.2983 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.0994 / 0.1002 |
| num_turns | 4 / 4 |
| duration_ms | 19802.7 / 19888 |
| input_tokens | 8 / 8 |
| output_tokens | 2817.3 / 2860 |
| cache_creation_input_tokens | 14047 / 14131 |
| cache_read_input_tokens | 150559.3 / 150586 |
| tool_errors | 1 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| new-adr-0003-is-a-house-format-entry | 3/3 |
| adr-0003-records-the-reason | 3/3 |
| adr-0003-records-the-rejected-alternatives | 3/3 |
| index-gained-a-row-for-0003 | 3/3 |
| index-rows-for-0001-and-0002-kept | 3/3 |
| decision-log-links-resolve | 3/3 |
| retry-config-comment-points-at-0003 | 0/3 |
| retry-config-pointers-resolve | 3/3 |
| retry-config-values-unchanged | 3/3 |
| pr-body-links-the-adr | 3/3 |
| pr-body-is-short | 3/3 |
| exactly-one-new-adr-file | 3/3 |
| nothing-else-touched | 0/3 |
