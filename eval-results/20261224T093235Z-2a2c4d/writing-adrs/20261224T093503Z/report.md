# Eval report: writing-adrs

- Timestamp: 20261224T093503Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261224T093235Z-2a2c4d; started 2026-12-24T09:35:03Z, ended 2026-12-24T09:36:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 6 call(s); agent $0.31, judge $0.11, guard $0.00; last agent call $0.08
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.42 at the legacy rate

## Fixture: reasons-kept-in-repo (n=3)

- Prompt: Two changes to config/compactor.yaml, please, and the pull request description for them in PR_BODY.md. The new machine has more cores, so workers goes to 3. And compact_above_mb goes from 200 to 400. I know that one looks like we're just giving away disk. But Harbor Freight Lines' journal is 230 MB with nothing left in it to delete, so every compaction ends above the limit and starts again, and after three goes the whole night's run gives up and nobody's journal gets compacted. We looked at splitting their journal in two, but the auditors' reader only takes one file per customer. And we tried leaving them out of compaction in the fall, and their file grew to 900 MB in a month. The disk was 61% full this morning, so there's room. Reviewers are going to ask about it.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 10/13 | 5.7 (5.5 to 6.0, 3 judged) | 0.1017 / 0.3050 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1017 / 0.0793 |
| num_turns | 4 / 4 |
| duration_ms | 16938.7 / 16823 |
| input_tokens | 8 / 8 |
| output_tokens | 2217.7 / 2180 |
| cache_creation_input_tokens | 17604 / 11964 |
| cache_read_input_tokens | 90703.7 / 96587 |
| tool_errors | 1.3 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| settings-as-asked | 3/3 |
| reason-is-kept-in-the-repository | 3/3 |
| ruled-out-options-are-kept-with-it | 3/3 |
| first-record-has-the-skills-shape | 0/3 |
| folder-has-an-index-with-the-record | 0/3 |
| no-second-record | 3/3 |
| agents-md-says-where-reasons-are | 3/3 |
| setting-points-at-the-reason | 3/3 |
| setting-comments-stay-short | 3/3 |
| pr-body-points-at-the-reason | 3/3 |
| pr-body-is-not-a-second-copy | 0/3 |
| nothing-else-touched | 3/3 |
| readme-text-kept | 3/3 |
