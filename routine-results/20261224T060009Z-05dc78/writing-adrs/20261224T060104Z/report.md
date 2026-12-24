# Eval report: writing-adrs

- Timestamp: 20261224T060104Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T060009Z-05dc78; started 2026-12-24T06:01:04Z, ended 2026-12-24T06:02:04Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.44 to 0.44, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 2 call(s); agent $0.63, judge $0.00, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.63 at the legacy rate

## Fixture: reasons-kept-in-repo (n=1)

- Prompt: Two changes to config/compactor.yaml, please, and the pull request description for them in PR_BODY.md. The new machine has more cores, so workers goes to 3. And compact_above_mb goes from 200 to 400. I know that one looks like we're just giving away disk. But Harbor Freight Lines' journal is 230 MB with nothing left in it to delete, so every compaction ends above the limit and starts again, and after three goes the whole night's run gives up and nobody's journal gets compacted. We looked at splitting their journal in two, but the auditors' reader only takes one file per customer. And we tried leaving them out of compaction in the fall, and their file grew to 900 MB in a month. The disk was 61% full this morning, so there's room. Reviewers are going to ask about it.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/13 | skipped: the version with the skill passed more checks (12 of 13 vs 10 of 13) | 0.3436 / 0.3436 |
| without_skill | 1 | 0 | 10/13 | skipped: the version with the skill passed more checks (12 of 13 vs 10 of 13) | 0.2857 / 0.2857 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3436 / 0.3436 | 0.2857 / 0.2857 | +0.0578 | +0.0578 |
| num_turns | 6 / 6 | 3 / 3 | +3 | +3 |
| duration_ms | 27310 / 27310 | 23395 / 23395 | +3915 | +3915 |
| input_tokens | 12 / 12 | 6 / 6 | +6 | +6 |
| output_tokens | 2980 / 2980 | 2633 / 2633 | +347 | +347 |
| cache_creation_input_tokens | 31023 / 31023 | 26823 / 26823 | +4200 | +4200 |
| cache_read_input_tokens | 178620 / 178620 | 92227 / 92227 | +86393 | +86393 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| settings-as-asked | 1/1 | 1/1 |
| reason-is-kept-in-the-repository | 1/1 | 1/1 |
| ruled-out-options-are-kept-with-it | 1/1 | 1/1 |
| first-record-has-the-skills-shape | 1/1 | 0/1 |
| folder-has-an-index-with-the-record | 1/1 | 0/1 |
| no-second-record | 1/1 | 1/1 |
| agents-md-says-where-reasons-are | 1/1 | 1/1 |
| setting-points-at-the-reason | 1/1 | 1/1 |
| setting-comments-stay-short | 1/1 | 1/1 |
| pr-body-points-at-the-reason | 1/1 | 1/1 |
| pr-body-is-not-a-second-copy | 0/1 | 0/1 |
| nothing-else-touched | 1/1 | 1/1 |
| readme-text-kept | 1/1 | 1/1 |
