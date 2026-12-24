# Eval report: writing-adrs

- Timestamp: 20261224T060423Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T060009Z-05dc78; started 2026-12-24T06:04:23Z, ended 2026-12-24T06:05:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.44 to 0.44, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.36 over 4 call(s); agent $0.29, judge $0.07, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.36 at the legacy rate

## Fixture: reasons-kept-in-repo (n=1)

- Prompt: Two changes to config/compactor.yaml, please, and the pull request description for them in PR_BODY.md. The new machine has more cores, so workers goes to 3. And compact_above_mb goes from 200 to 400. I know that one looks like we're just giving away disk. But Harbor Freight Lines' journal is 230 MB with nothing left in it to delete, so every compaction ends above the limit and starts again, and after three goes the whole night's run gives up and nobody's journal gets compacted. We looked at splitting their journal in two, but the auditors' reader only takes one file per customer. And we tried leaving them out of compaction in the fall, and their file grew to 900 MB in a month. The disk was 61% full this morning, so there's room. Reviewers are going to ask about it.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/13 | 5.5 (5.5 to 5.5, 1 judged) | 0.1399 / 0.1399 |
| without_skill | 1 | 0 | 10/13 | 5.8 (5.8 to 5.8, 1 judged) | 0.1472 / 0.1472 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1399 / 0.1399 | 0.1472 / 0.1472 | -0.0073 | -0.0073 |
| num_turns | 4 / 4 | 4 / 4 | 0 | 0 |
| duration_ms | 18228 / 18228 | 21525 / 21525 | -3297 | -3297 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 2209 / 2209 | 2821 / 2821 | -612 | -612 |
| cache_creation_input_tokens | 26122 / 26122 | 26432 / 26432 | -310 | -310 |
| cache_read_input_tokens | 132942 / 132942 | 132501 / 132501 | +441 | +441 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| settings-as-asked | 1/1 | 1/1 |
| reason-is-kept-in-the-repository | 1/1 | 1/1 |
| ruled-out-options-are-kept-with-it | 1/1 | 1/1 |
| first-record-has-the-skills-shape | 0/1 | 0/1 |
| folder-has-an-index-with-the-record | 0/1 | 0/1 |
| no-second-record | 1/1 | 1/1 |
| agents-md-says-where-reasons-are | 1/1 | 1/1 |
| setting-points-at-the-reason | 1/1 | 1/1 |
| setting-comments-stay-short | 1/1 | 1/1 |
| pr-body-points-at-the-reason | 1/1 | 1/1 |
| pr-body-is-not-a-second-copy | 0/1 | 0/1 |
| nothing-else-touched | 1/1 | 1/1 |
| readme-text-kept | 1/1 | 1/1 |
