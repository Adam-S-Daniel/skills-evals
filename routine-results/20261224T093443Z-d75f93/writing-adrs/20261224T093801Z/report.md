# Eval report: writing-adrs

- Timestamp: 20261224T093801Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261224T093443Z-d75f93; started 2026-12-24T09:38:01Z, ended 2026-12-24T09:39:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 6 call(s); agent $0.35, judge $0.15, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: partial-supersede (n=3)

- Prompt: Two changes to config/runners.yaml, and the pull request description to go with them in PR_BODY.md please. Release builds have moved to build-03. And the nightly rebuild should sign with the shared key: asking the key service for a key per run fails about one night in five, because it rate-limits us and the rebuild asks for sixty in a few minutes. The vendor won't raise the limit before their spring release, and retrying until a key comes through ran past 6 AM, when the stores open. build-07 has been on the isolated network since November, so nobody outside can get at the key there. Laptops and release builds keep per-run keys. The reviewers will want to know why the rebuild changes.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 12.3/13 | 8.0 (7.8 to 8.4, 3 judged) | 0.1180 / 0.3540 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1180 / 0.1093 |
| num_turns | 4.7 / 4 |
| duration_ms | 27610.3 / 23830 |
| input_tokens | 9.3 / 8 |
| output_tokens | 3895.7 / 3263 |
| cache_creation_input_tokens | 16726.3 / 16750 |
| cache_read_input_tokens | 121148 / 98702 |
| tool_errors | 1.3 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| new-entry-0011-in-house-format | 3/3 |
| one-new-entry-and-no-number-twice | 3/3 |
| new-entry-gives-the-reason | 3/3 |
| new-entry-gives-the-rejected-alternatives | 3/3 |
| new-entry-names-0004 | 3/3 |
| old-entry-body-as-written | 3/3 |
| old-entry-points-at-0011-as-a-partial-change | 3/3 |
| index-does-not-retire-0004 | 3/3 |
| index-gained-a-row-for-0011 | 3/3 |
| code-points-at-0011 | 1/3 |
| pr-body-names-the-new-entry | 3/3 |
| runner-settings-as-asked | 3/3 |
| other-entries-untouched | 3/3 |
